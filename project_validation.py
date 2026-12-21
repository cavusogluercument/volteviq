"""Bounded JSON import and preliminary network schema validation."""
import json
from design import analyze_network
def _unique(pairs):
    result={}
    for k,v in pairs:
        if k in result: raise ValueError("Duplicate JSON key")
        result[k]=v
    return result
def _invalid(value):
    raise ValueError("Nonfinite JSON number")
def import_network(raw):
    if not isinstance(raw,bytes) or len(raw)>2_000_000: raise ValueError("Invalid file size or type")
    try:
        data=json.loads(raw.decode("utf-8"),object_pairs_hook=_unique,parse_constant=_invalid)
    except (UnicodeError,RecursionError) as exc:
        raise ValueError("Invalid project encoding or nesting") from exc
    if not isinstance(data,dict): raise ValueError("Expected project object")
    nodes=data.get("nodes"); edges=data.get("edges")
    if not isinstance(nodes,list) or not isinstance(edges,list) or not nodes or len(nodes)>10000 or len(edges)>20000: raise ValueError("Invalid network size")
    for n in nodes:
        if not isinstance(n,dict) or not {"id","x","y"}.issubset(n): raise ValueError("Invalid node schema")
        if not isinstance(n["id"],str) or any(type(n[k]) not in (int,float) for k in ("x","y")): raise ValueError("Invalid node types")
    for e in edges:
        if not isinstance(e,dict) or not {"id","start","end","cable"}.issubset(e): raise ValueError("Invalid edge schema")
        if any(not isinstance(e[k],str) for k in ("id","start","end","cable")): raise ValueError("Invalid edge types")
    try:
        report=analyze_network(nodes,edges)
    except OverflowError as exc:
        raise ValueError("Coordinate out of range") from exc
    return {"nodes":nodes,"edges":edges,"report":report}
