"""Conceptual electrical SVG symbols; not certified IEC drawings."""
from html import escape
SYMBOL_PATHS={
"transformer":'<circle cx="-7" cy="0" r="9"/><circle cx="7" cy="0" r="9"/>',
"breaker":'<rect x="-12" y="-10" width="24" height="20"/><path d="M-8 7 L8 -7"/>',
"isolator":'<path d="M-16 0 H-8 M-8 0 L8 -10 M8 0 H16"/><circle cx="8" cy="0" r="2"/>',
"fuse":'<path d="M-16 0 H16"/><rect x="-9" y="-5" width="18" height="10"/>',
"busbar":'<path d="M-18 0 H18" stroke-width="5"/>',
"contactor":'<rect x="-10" y="-10" width="20" height="20"/><path d="M-7 7 L7 -7"/>',
"motor":'<circle r="14"/><text y="5" text-anchor="middle" fill="#334155" stroke="none">M</text>',
"generator":'<circle r="14"/><text y="5" text-anchor="middle" fill="#334155" stroke="none">G</text>',
"earth":'<path d="M0 -15 V0 M-14 0 H14 M-9 5 H9 M-4 10 H4"/>',
"pole":'<circle r="7"/><path d="M-14 0 H14"/>',
"subscriber":'<path d="M-14 0 L0 -12 L14 0 V13 H-14 Z"/>',
"panel":'<rect x="-14" y="-12" width="28" height="24"/><path d="M-9 -5 H9 M-9 3 H9"/>',
}
def symbol_svg(kind,x=0,y=0):
    if kind not in SYMBOL_PATHS: raise ValueError("Unknown symbol")
    x,y=float(x),float(y)
    from math import isfinite
    if not isfinite(x) or not isfinite(y): raise ValueError("Invalid coordinates")
    return f'<g transform="translate({x} {y})" stroke="#334155" stroke-width="1.5" fill="none">{SYMBOL_PATHS[kind]}</g>'
def gallery_svg():
    parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 360"><rect width="600" height="360" fill="white"/>']
    for i,k in enumerate(SYMBOL_PATHS):
        x,y=75+150*(i%4),45+120*(i//4)
        parts.extend([symbol_svg(k,x,y),f'<text x="{x}" y="{y+35}" text-anchor="middle" font-size="12">{escape(k)}</text>'])
    return "".join(parts)+"</svg>"
