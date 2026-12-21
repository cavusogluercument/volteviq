"""Conceptual diagram markers, not certified IEC symbols."""
SYMBOLS = {
    "Trafo": ("s", "TR"),
    "AG direği": ("o", "AG"),
    "OG direği": ("^", "OG"),
    "Pano": ("s", "P"),
    "Sayaç": ("D", "M"),
    "Kesici": ("X", "CB"),
    "Ayırıcı": ("x", "DS"),
    "Topraklama": ("v", "PE"),
    "Abone": ("p", "A"),
    "Bağlantı": (".", "J"),
}
def symbol_for(kind):
    if kind not in SYMBOLS:
        raise ValueError("Unknown symbol type")
    return SYMBOLS[kind]
