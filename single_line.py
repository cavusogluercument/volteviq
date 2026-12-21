"""Radial single-line diagram, SVG export with escaped labels."""
from collections import defaultdict, deque
from html import escape
from electrical_symbols import SYMBOL_PATHS, symbol_svg
def single_line(nodes, edges, source):
    by_id={n["id"]:n for n in nodes}
    if len(by_id)!=len(nodes) or source not in by_id or len(nodes)>500:
        raise ValueError("Invalid nodes or source")
    adj=defaultdict(list)
    for e in edges:
        a,b=e["start"],e["end"]
        if a not in by_id or b not in by_id or a==b: raise ValueError("Invalid connection")
        adj[a].append((b,e)); adj[b].append((a,e))
    if len(edges)!=len(nodes)-1: raise ValueError("Radial tree required")
    q=deque([(source,0)]); seen={source}; levels=defaultdict(list); links=[]
    while q:
        a,d=q.popleft(); levels[d].append(a)
        for b,e in adj[a]:
            if b in seen: continue
            seen.add(b); q.append((b,d+1)); links.append((a,b,e))
    if len(seen)!=len(nodes): raise ValueError("Disconnected network")
    width=max(640,220*len(levels)); height=max(240,110*max(map(len,levels.values()))+60)
    pos={a:(100+220*d,60+110*i) for d,ids in levels.items() for i,a in enumerate(ids)}
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">','<rect width="100%" height="100%" fill="white"/>']
    for a,b,e in links:
        x,y=pos[a]; u,v=pos[b]
        parts.append(f'<path d="M{x+65} {y} H{(x+u)/2} V{v} H{u-65}" fill="none" stroke="#334155" stroke-width="2"/>')
        parts.append(f'<text x="{(x+u)/2}" y="{min(y,v)-8}" font-size="10" text-anchor="middle">{escape(str(e.get("cable","")))}</text>')
    for a,(x,y) in pos.items():
        n=by_id[a]; label=escape(str(n.get("kind","node"))); name=escape(str(a))
        if n.get("kind") in SYMBOL_PATHS:
            parts.append(symbol_svg(n["kind"],x,y-12))
            parts.append(f'<text x="{x}" y="{y+19}" text-anchor="middle" font-size="12">{name}</text>')
            continue
        parts.append(f'<rect x="{x-65}" y="{y-25}" width="130" height="50" rx="5" fill="#e0f2fe" stroke="#0369a1"/><text x="{x}" y="{y-3}" text-anchor="middle" font-size="13">{name}</text><text x="{x}" y="{y+14}" text-anchor="middle" font-size="11">{label}</text>')
    return "".join(parts)+"</svg>"
