"""Build a Windows or host-platform one-directory executable using PyInstaller."""
import subprocess
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    subprocess.run([sys.executable,str(ROOT/"packaging/third_party.py")],cwd=ROOT,check=True)
    args=[sys.executable,"-m","PyInstaller","--noconfirm","--clean","--onedir","--name","Volteviq",
          "--paths",str(ROOT),"--collect-all","streamlit","--recursive-copy-metadata","streamlit",
          "--collect-data","ezdxf","--copy-metadata","ezdxf","--copy-metadata","matplotlib",
          "--copy-metadata","reportlab","--copy-metadata","openpyxl"]
    for name in ("app.py","VERSION","LICENSE","docs","examples","cad",".streamlit","THIRD_PARTY"):
        src=ROOT/name
        target=name if src.is_dir() else "."
        args.extend(["--add-data",f"{src}:{target}"])
    # App script is launched dynamically by Streamlit; explicitly analyze all local modules.
    for module in sorted(ROOT.glob("*.py")):
        if module.stem not in {"app","desktop_launcher"}:
            args.extend(["--hidden-import",module.stem,"--add-data",f"{module}:."])
    args.append(str(ROOT/"desktop_launcher.py"))
    subprocess.run(args, cwd=ROOT,check=True)
if __name__=="__main__":
    main()
