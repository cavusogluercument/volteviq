"""Launch the bundled Streamlit application on loopback. No system Python required."""
from __future__ import annotations
import argparse
import multiprocessing
import os
from pathlib import Path
import socket
import sys
import threading
import time
import urllib.request
import webbrowser

def free_port():
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1",0))
        return sock.getsockname()[1]

def open_when_ready(port):
    url=f"http://127.0.0.1:{port}"
    for _ in range(120):
        try:
            with urllib.request.urlopen(url+"/_stcore/health",timeout=1) as response:
                if response.status==200:
                    webbrowser.open(url)
                    return
        except OSError:
            time.sleep(1)

def main():
    parser=argparse.ArgumentParser(description="Volteviq Studio")
    parser.add_argument("--port",type=int,default=0)
    parser.add_argument("--no-browser",action="store_true")
    parser.add_argument("--version",action="store_true")
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    if args.version:
        print((root/"VERSION").read_text().strip())
        return 0
    if not 0<=args.port<=65535:
        parser.error("Invalid port")
    port=args.port or free_port()
    # Resolve relative data override against the caller's directory before entering assets.
    if os.environ.get("VOLTEVIQ_DATA_DIR"):
        os.environ["VOLTEVIQ_DATA_DIR"]=str(Path(os.environ["VOLTEVIQ_DATA_DIR"]).expanduser().resolve())
    os.chdir(root)
    # Streamlit discovers bundled app.py as a data file. Never serve beyond loopback.
    from streamlit.web import cli
    if not args.no_browser:
        threading.Thread(target=open_when_ready,args=(port,),daemon=True).start()
    # Keep CORS/XSRF protections enabled. Disable telemetry and source watching.
    sys.argv=["streamlit","run",str(root/"app.py"),"--server.address=127.0.0.1",
              f"--server.port={port}","--server.headless=true","--browser.gatherUsageStats=false",
              "--server.fileWatcherType=none","--server.runOnSave=false",
              "--global.developmentMode=false"]
    return cli.main()

if __name__=="__main__":
    multiprocessing.freeze_support()
    raise SystemExit(main())
