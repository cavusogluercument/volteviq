"""Record installed Python dependency metadata and available licence texts."""
from importlib.metadata import distributions
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]/"THIRD_PARTY"
root.mkdir(exist_ok=True)
entries=[]
for d in sorted(distributions(),key=lambda x:x.metadata.get("Name","").casefold()):
    name=d.metadata.get("Name","unknown")
    if not all(c.isalnum() or c in "-_." for c in name):
        continue
    texts=[]
    for f in d.files or []:
        if not any(k in f.name.lower() for k in ("license","licence","copying","notice")):
            continue
        if ".dist-info" not in str(f): continue
        p=d.locate_file(f)
        if p.is_file() and p.stat().st_size<2_000_000:
            target=root/name/f.name
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(p.read_bytes());texts.append(str(target.relative_to(root)))
    entries.append({"name":name,"version":d.version,"license":d.metadata.get("License-Expression") or d.metadata.get("License"),"files":texts})
(root/"inventory.json").write_text(json.dumps(entries,indent=2,ensure_ascii=False),encoding="utf-8")
