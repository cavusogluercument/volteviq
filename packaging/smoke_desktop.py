"""Run installed/frozen UI via loopback in a clean, temporary data directory."""
from __future__ import annotations
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

def main():
    exe=Path(sys.argv[1]).resolve()
    with socket.socket() as sock:
        sock.bind(("127.0.0.1",0))
        port=sock.getsockname()[1]
    with tempfile.TemporaryDirectory() as tmp:
        env={**os.environ,"VOLTEVIQ_DATA_DIR":tmp}
        log=Path(tmp)/"desktop.log"
        with log.open("wb") as output:
            proc=subprocess.Popen([str(exe),"--no-browser","--port",str(port)],env=env,
                                  stdout=output,stderr=subprocess.STDOUT)
            try:
                url=f"http://127.0.0.1:{port}"
                for _ in range(180):
                    if proc.poll() is not None:
                        raise RuntimeError("Desktop exited before readiness")
                    try:
                        with urllib.request.urlopen(url+"/_stcore/health",timeout=1) as resp:
                            if resp.status==200: break
                    except OSError: time.sleep(1)
                else: raise RuntimeError("Desktop health check timed out")
                with sync_playwright() as p:
                    b=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
                    page=b.new_page()
                    page.goto(url)
                    expect(page.get_by_role("heading",name="Volteviq Studio",exact=True)).to_be_visible(timeout=60000)
                    for name in ["Poz kütüphanesi","CAD aktarımı","Doğrulama merkezi"]:
                        page.get_by_text(name,exact=True).first.click()
                        page.wait_for_timeout(1000)
                        if page.get_by_test_id("stException").count():
                            raise RuntimeError("Frozen app exception: "+name)
                    expect(page.get_by_text("13/13",exact=True)).to_be_visible(timeout=30000)
                    b.close()
                print("Frozen UI health, three modules and benchmark passed")
            finally:
                proc.terminate()
                try: proc.wait(timeout=10)
                except subprocess.TimeoutExpired: proc.kill();proc.wait()
                if log.exists(): print(log.read_text(encoding="utf-8",errors="replace")[-6000:])
if __name__=="__main__":
    main()
