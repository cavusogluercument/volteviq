"""Local, versioned catalogue import. No tariff content is bundled or scraped."""
from __future__ import annotations
import csv
import hashlib
import io
import json
import re
import sqlite3
from collections import Counter
from contextlib import closing
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
from zipfile import ZipFile, BadZipFile
from openpyxl import load_workbook

FIELDS = ("code", "description", "unit", "unit_price")
SOURCES = {
    "TEDAŞ": "https://birimfiyat.tedas.gov.tr/",
    "YFK / ÇŞİDB": "https://yfk.csb.gov.tr/aylik-guncel-rayic-ve-birim-fiyat-listeleri-113351",
    "Kullanıcı / Demo": "",
}
MAX_BYTES = 25_000_000
MAX_ROWS = 100_000
MAX_COLUMNS = 256

def _check(data):
    if not isinstance(data, bytes) or not data or len(data) > MAX_BYTES:
        raise ValueError("Dosya boyutu geçersiz (25 MB üst sınır).")

def parse_price(value, decimal_style="tr"):
    """Explicit decimal convention, never infer ambiguous thousands separators."""
    if isinstance(value, bool) or value is None:
        raise ValueError("Geçersiz birim fiyat.")
    if isinstance(value, (int, float, Decimal)):
        s = str(value)
    else:
        s = str(value).strip()
        if decimal_style == "tr":
            if not re.fullmatch(r"(?:\d+|\d{1,3}(?:\.\d{3})+)(?:,\d+)?", s):
                raise ValueError("Türkçe sayı biçimi bekleniyor.")
            s = s.replace(".", "").replace(",", ".")
        elif decimal_style == "dot":
            if not re.fullmatch(r"(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?", s):
                raise ValueError("Noktalı ondalık sayı bekleniyor.")
            s = s.replace(",", "")
        else:
            raise ValueError("Bilinmeyen sayı biçimi.")
    try:
        v = Decimal(s)
    except InvalidOperation as e:
        raise ValueError("Geçersiz birim fiyat.") from e
    if not v.is_finite() or v < 0 or v > Decimal("1000000000000") or v.as_tuple().exponent < -12:
        raise ValueError("Fiyat geçerli aralıkta değil.")
    return v

def _workbook(data):
    try:
        with ZipFile(io.BytesIO(data)) as z:
            if sum(x.file_size for x in z.infolist()) > 200_000_000 or len(z.infolist()) > 2000:
                raise ValueError("Excel arşivi çok büyük.")
        return load_workbook(io.BytesIO(data), read_only=True, data_only=False, keep_links=False)
    except (BadZipFile, OSError, KeyError) as e:
        raise ValueError("Geçersiz XLSX dosyası.") from e

def sheet_names(data, filename):
    _check(data)
    if Path(filename).suffix.lower() == ".csv":
        return ["CSV"]
    if Path(filename).suffix.lower() != ".xlsx":
        raise ValueError("CSV veya XLSX gerekiyor.")
    wb = _workbook(data)
    try:
        return list(wb.sheetnames)
    finally:
        wb.close()

def _read_rows(data, filename, sheet, delimiter):
    _check(data)
    if Path(filename).suffix.lower() == ".csv":
        if delimiter not in (",", ";", "\t"):
            raise ValueError("Geçersiz CSV ayırıcı.")
        try:
            raw = data.decode("utf-8-sig")
        except UnicodeDecodeError:
            try:
                raw = data.decode("cp1254")
            except UnicodeDecodeError as e:
                raise ValueError("CSV UTF-8 veya Windows-1254 olmalı.") from e
        for row in csv.reader(io.StringIO(raw), delimiter=delimiter, strict=True):
            yield row
    else:
        if Path(filename).suffix.lower() != ".xlsx":
            raise ValueError("CSV veya XLSX gerekiyor.")
        wb = _workbook(data)
        try:
            ws = wb[sheet]
            if (ws.max_column or 0) > MAX_COLUMNS or (ws.max_row or 0) > MAX_ROWS + 100:
                raise ValueError("Excel tablo boyutu çok büyük.")
            for row in ws.iter_rows(values_only=True, max_col=min(ws.max_column or MAX_COLUMNS, MAX_COLUMNS)):
                yield row
        finally:
            wb.close()

def headers(data, filename, sheet, header_row=1, delimiter=","):
    if not 1 <= header_row <= 100:
        raise ValueError("Başlık satırı 1–100 olmalı.")
    for i, row in enumerate(_read_rows(data, filename, sheet, delimiter), 1):
        if i == header_row:
            if len(row) > MAX_COLUMNS:
                raise ValueError("Çok fazla sütun.")
            names = [str(x).strip() if x is not None else "" for x in row]
            # Preserve column positions even if official sheets contain blank/duplicate headers.
            return [f"{j+1}: {x or '(boş)'}" for j, x in enumerate(names)]
    raise ValueError("Başlık satırı bulunamadı.")

def parse_catalog(data, filename, *, sheet="CSV", header_row=1, delimiter=",",
                  columns=None, decimal_style="tr"):
    labels = headers(data, filename, sheet, header_row, delimiter)
    if columns is None:
        names = [x.split(": ", 1)[1].casefold() for x in labels]
        try:
            columns = {k: names.index(k) for k in FIELDS}
        except ValueError as e:
            raise ValueError("Dört sütunu eşleştirin.") from e
    if set(columns) != set(FIELDS) or len(set(columns.values())) != 4 or any(type(x) is not int or not 0 <= x < len(labels) for x in columns.values()):
        raise ValueError("Geçersiz sütun eşleştirmesi.")
    result = {}
    for i, row in enumerate(_read_rows(data, filename, sheet, delimiter), 1):
        if i <= header_row:
            continue
        if i - header_row > MAX_ROWS:
            raise ValueError("Çok fazla katalog satırı.")
        if not any(x is not None and str(x).strip() for x in row):
            continue
        try:
            vals = {k: row[j] if j < len(row) else None for k,j in columns.items()}
            if any(isinstance(v, str) and v.startswith("=") for v in vals.values()):
                raise ValueError("Formül hücreleri kabul edilmez; değerleri yapıştırın.")
            if any(vals[k] is None or not str(vals[k]).strip() for k in FIELDS):
                raise ValueError("Eksik alan.")
            # Numeric codes lose leading zeros in spreadsheets. Preserve text codes only.
            if not isinstance(vals["code"], str):
                raise ValueError("Poz kodlarını Excel'de metin olarak kaydedin.")
            code, desc, unit = (str(vals[k]).strip() for k in ("code", "description", "unit"))
            if len(code)>100 or len(desc)>2000 or len(unit)>80 or code in result:
                raise ValueError("Yinelenen poz veya alan uzunluğu hatası.")
            result[code] = {"description": desc, "unit": unit, "unit_price": parse_price(vals["unit_price"], decimal_style)}
        except (ValueError, TypeError) as e:
            raise ValueError(f"Satır {i}: {e}") from e
    if not result:
        raise ValueError("Katalog boş.")
    return result

def make_metadata(data, filename, source, effective, reference, terms_confirmed):
    _check(data)
    if source not in SOURCES:
        raise ValueError("Geçersiz kaynak.")
    if source != "Kullanıcı / Demo" and not terms_confirmed:
        raise ValueError("Kullanım yetkisini doğrulayın.")
    try:
        effective = date.fromisoformat(str(effective)).isoformat()
    except ValueError as e:
        raise ValueError("Geçerlilik tarihi geçersiz.") from e
    reference = str(reference).strip()
    if source != "Kullanıcı / Demo" and not reference:
        raise ValueError("Kaynak belge/sözleşme referansı gerekli.")
    return {"source": source, "effective": effective, "reference": reference,
            "source_url": SOURCES[source], "file": Path(filename).name,
            "sha256": hashlib.sha256(data).hexdigest(),
            "verification": "user_asserted_not_independently_verified"}

class CatalogStore:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.path)) as c, c:
            c.execute("CREATE TABLE IF NOT EXISTS catalog_snapshots (id TEXT PRIMARY KEY, metadata TEXT NOT NULL, prices TEXT NOT NULL)")
    def save(self, metadata, catalog):
        meta_json = json.dumps(metadata, sort_keys=True, ensure_ascii=False)
        prices_json = json.dumps(catalog, sort_keys=True, ensure_ascii=False, default=str)
        key = hashlib.sha256((meta_json + "\n" + prices_json).encode()).hexdigest()
        with closing(sqlite3.connect(self.path)) as c, c:
            c.execute("INSERT OR IGNORE INTO catalog_snapshots VALUES (?,?,?)", (key, meta_json, prices_json))
        return key
    def list(self):
        with closing(sqlite3.connect(self.path)) as c:
            return [(k,json.loads(m)) for k,m in c.execute("SELECT id,metadata FROM catalog_snapshots ORDER BY rowid DESC")]
    def load(self, key):
        with closing(sqlite3.connect(self.path)) as c:
            row = c.execute("SELECT metadata,prices FROM catalog_snapshots WHERE id=?", (key,)).fetchone()
        if row is None:
            raise ValueError("Katalog bulunamadı.")
        meta, cat = map(json.loads, row)
        for item in cat.values():
            item["unit_price"] = Decimal(item["unit_price"])
        return meta, cat
