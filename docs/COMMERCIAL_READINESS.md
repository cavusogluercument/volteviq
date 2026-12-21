# Commercial readiness — RC4

## Catalog access

- TEDAŞ official portal: https://birimfiyat.tedas.gov.tr/ . The portal describes a
  separate Excel data licence for software firms (Type 4). The authorised data
  owner must acquire the appropriate access and confirm permitted uses. No paid
  data, account credentials or third-party catalogue is included.
- YFK official monthly index:
  https://yfk.csb.gov.tr/aylik-guncel-rayic-ve-birim-fiyat-listeleri-113351 .
  December 2026 electrical unit prices (effective 1 December):
  https://webdosya.csb.gov.tr/v2/yfk/2026/12/2026-aral-k-elektrik-birim-fiyatlar-20261203133456.pdf .
  This PDF was not available for programmatic inspection; do not claim its rows are imported.
  Use a permitted CSV/XLSX copy, converted and verified against the PDF. No official
  values are republished.
- Import CSV/XLSX, select header row, worksheet, separator, decimal convention and
  four distinct columns. Keep codes as text. Only values (no formulas), unique
  codes, explicit units and finite prices are accepted. Save source, effective
  date, reference and upload SHA-256 in a local SQLite snapshot; select it for cost
  estimates. User source attestations are not publisher authentications.
- YFK PDF-to-table conversion and full TEDAŞ supplier schema validation require
  actual permitted files. Exports contain provenance if the active catalogue
  is selected.

## CAD

DXF input/output accepts LINE and straight planar POLYLINE/LWPOLYLINE segments.
Drawing-unit scale must be known; outputs are metres. Unsupported entities, blocks,
arcs, elevations, zero-length segments and geometry that cannot be faithfully
flattened are reported, not silently counted as cable. Geometry is not electrical
topology. No native lossless DWG reader or writer is bundled.

For an authorised installation of ODA File Converter, set
VOLTEVIQ_DWG_CONVERTER to its absolute executable path, and confirm commercial usage
rights in the UI. See https://www.opendesign.com/faq/question/what-are-oda-viewer-and-oda-file-converter
and https://www.opendesign.com/guestfiles/oda_file_converter . The free download is
for noncommercial use by nonmembers; tool is not redistributed. The adapter
converts DWG to a temporary DXF and imports supported geometry. Regression tests
mock the converter contract; real DWG fidelity awaits a licensed tool and fixtures.

TPRO: exact vendor and schema have not been established. A permitted neutral DXF
export can be imported; native TPRO file parsing, round-trip and compatibility
are not claimed. Supply a vendor/version and sanitised sample plus its reference
export to qualify integration.

## Verification

13 fixed benchmarks, four published worked-example comparisons from the Electrical
Installation Guide, and additional analytical fixtures verify selected numerical
behaviour. Review source references/tolerances in the validation center. A
separate, qualified reviewer must complete [independent acceptance](INDEPENDENT_ACCEPTANCE.md).

## Windows

The release workflow packages Python and dependencies via PyInstaller, compiles a
per-user NSIS setup executable, installs on the Windows runner, exercises the
bundled app in Chromium, and uninstalls. The prerelease is gated on these checks.
The installer is unsigned; customer machine, corporate antivirus, accessibility,
dependency compliance, software supply-chain and independent field acceptance
remain outstanding. End-user data lives outside the install folder and is not
intentionally removed by the uninstaller.
