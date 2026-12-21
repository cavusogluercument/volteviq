"""Minimal ASCII DXF R12 export; coordinates are metres by convention."""
from design import analyze_network
from layers import LAYERS
def export_dxf(stream,nodes,edges):
    report=analyze_network(nodes,edges)
    points={str(n["id"]).strip():(float(n["x"]),float(n["y"])) for n in nodes}
    mapping={str(e["id"]).strip():e.get("layer","AG") for e in edges}
    names={"AG":"LV","OG":"MV","Aydınlatma":"LIGHT","Topraklama":"EARTH","Bina":"BUILDING","Kablo":"CABLE","Açıklama":"NOTES"}
    if any(k not in LAYERS for k in mapping.values()): raise ValueError("Invalid layer")
    pairs=[]
    def add(*values): pairs.extend(str(v) for v in values)
    add(0,"SECTION",2,"HEADER",9,"$ACADVER",1,"AC1009",0,"ENDSEC")
    add(0,"SECTION",2,"TABLES",0,"TABLE",2,"LAYER",70,len(names)+2)
    for i,name in enumerate(["0","NODES",*names.values()]):
        add(0,"LAYER",2,name,70,0,62,i%7+1,6,"CONTINUOUS")
    add(0,"ENDTAB",0,"ENDSEC",0,"SECTION",2,"ENTITIES")
    for s in report["segments"]:
        a,b=points[s["start"]],points[s["end"]]
        add(0,"LINE",8,names[mapping[s["id"]]],10,a[0],20,a[1],30,0,11,b[0],21,b[1],31,0)
    for key,(x,y) in points.items():
        add(0,"CIRCLE",8,"NODES",10,x,20,y,30,0,40,.5)
        label=key.encode("ascii","replace").decode().replace("\n"," ").replace("\r"," ")
        add(0,"TEXT",8,"NOTES",10,x+1,20,y+1,30,0,40,.8,1,label)
    add(0,"ENDSEC",0,"EOF")
    stream.write("\n".join(pairs)+"\n")
    return report
