"""Display layers; visibility does not affect engineering quantities."""
LAYERS = {"AG":"#0891b2","OG":"#dc2626","Aydınlatma":"#ca8a04","Topraklama":"#16a34a","Bina":"#64748b","Kablo":"#7c3aed","Açıklama":"#475569"}
def visible_segments(segments, edges, visible):
    mapping = {str(e["id"]).strip():e.get("layer","AG") for e in edges}
    if any(layer not in LAYERS for layer in mapping.values()):
        raise ValueError("Unknown drawing layer")
    return [dict(s,layer=mapping[s["id"]]) for s in segments if mapping[s["id"]] in visible]
