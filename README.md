# Volteviq Studio

**Electrical engineering design, calculation, quantity takeoff, cost and field workflow.**

[![Python tests](https://github.com/cavusogluercument/volteviq/actions/workflows/tests.yml/badge.svg)](https://github.com/cavusogluercument/volteviq/actions/workflows/tests.yml)
[![Windows distribution](https://github.com/cavusogluercument/volteviq/actions/workflows/windows.yml/badge.svg)](https://github.com/cavusogluercument/volteviq/actions/workflows/windows.yml)

[Release candidates](https://github.com/cavusogluercument/volteviq/releases) · [Screenshot gallery](docs/SCREENSHOTS.md) · [Türkçe kullanım kılavuzu](docs/USER_GUIDE_TR.md) · [English guide](docs/USER_GUIDE_EN.md)

**Version: 1.0.0-rc.4** — open-source evaluation and education software, not a certified engineering or construction-payment product.

Volteviq; elektrik tesisatı, AG/OG şebeke, abone bağlantısı, metraj, keşif, yeşil defter, hakediş ve uygulamalı mühendislik eğitimi için geliştirilmiş bir ön tasarım çalışma alanıdır.

## Commercial readiness / Ticari hazırlık

[Current capabilities and external gates](docs/COMMERCIAL_READINESS.md) · [Independent acceptance dossier](docs/INDEPENDENT_ACCEPTANCE.md)

- Local, versioned TEDAŞ/YFK CSV/XLSX catalogue import with provenance (licensed data must be supplied by the user).
- DXF geometry exchange and optional licensed DWG conversion; native TPRO files are not supported.
- Benchmark evidence: 13 numerical cases; not an independent engineer approval.
- Windows EXE setup and installed-app smoke test are release gates.

## Workspaces / Modüller

| Area | Features |
| --- | --- |
| Project center | Local SQLite project registry and guided project checklist |
| CAD and network | Coordinate layout, layer filters, SVG sketch editor, radial single-line diagram, JSON and basic ASCII DXF |
| Electrical and mechanical | Load current, voltage drop, preliminary sag, network review, connection sizing and screening |
| Building and panel | Circuit and motor schedules, aggregate loads, theoretical reactive compensation |
| GIS and 3D quantities | WGS84 route preview, GeoJSON/KML, straight-line 3D quantity calculation |
| Cost and procurement | User price catalog, takeoff, estimate, unit cost analysis, inventory and tender screening |
| Field and reports | Measurement ledger, approved-only illustrative period payment, provisional final reconciliation, CSV/XLSX/PDF/JSON |
| Integrated project | Example-driven workflow from geometry to quantities, cost, procurement and payment |
| Telemetry | Offline sample analysis and data-gap screening |
| Academy | 26 Turkish lessons, five bilingual quiz questions, rule-based engineering review |

Additional library-level calculation engines cover transformer demand, lighting, solar, earthing, short circuit, PLC I/O, backup power, EV charging and linearized radial flow. Not all engines have dedicated Studio screens. See [examples](examples/) and the [engineering reference](docs/ENGINEERING_REFERENCE.md).

## Application / Uygulama

| AG/OG network designer | Building designer |
| --- | --- |
| ![AG/OG Studio](screenshots/17-studio.png) | ![Building Studio](screenshots/19-studio.png) |
| **CAD sketch editor** | **Cost and estimation** |
| ![CAD editor](screenshots/27-cad.png) | ![Cost workspace](screenshots/23-studio.png) |

[View the application gallery (RC3 baseline; RC4 captures in release)](docs/SCREENSHOTS.md). Data shown is synthetic.

## Quick start / Kurulum

Python 3.12 recommended.

```bash
git clone https://github.com/cavusogluercument/volteviq.git
cd volteviq
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1
```

Open `cad/index.html` directly in a browser for the standalone CAD sketch editor.
It exchanges JSON files with Studio workflows; there is no live CAD/Studio synchronization.

### Windows

Download the source distribution from [Releases](https://github.com/cavusogluercument/volteviq/releases), or use the repository source. Extract to a permanent directory, install Python 3.12, review and run `install.ps1` in PowerShell and open the Volteviq Studio desktop shortcut or `start.cmd`. Internet is required for dependencies. The source archive is not an installer. RC4 release publication requires a separately built, smoke-tested Windows Setup EXE.

### Local data

Existing `~/.voltrivex/projects.db` is reused after the brand change. New installations use `~/.volteviq/projects.db`. Set `VOLTEVIQ_DATA_DIR` to specify another folder. Back up the registry before modifying installations. The registry stores project metadata, not every edited module's state.

## Validation and development

```bash
python -m unittest discover -s tests -v
```

Python and Windows Actions run the test suite. The screenshot workflow launches the application and captures 28 Studio pages plus CAD; the script exercises calculated examples, quiz submission, CAD drawing, undo/redo and JSON round trip. The release workflow gates candidate publishing on Linux, Windows and browser checks.

- [Validation status](docs/VALIDATION_STATUS.md)
- [Release notes](docs/RELEASE_NOTES.md) and [changelog](CHANGELOG.md)
- [Architecture](docs/ARCHITECTURE.md) and [engineering reference](docs/ENGINEERING_REFERENCE.md)
- [Academy](docs/academy/) and [contributing](CONTRIBUTING.md)

## Important limitations / Sınırlar

All engineering results are preliminary. Synthetic prices are not official TEDAŞ/ÇŞİDB catalogs; authorised user files may be imported locally. Native TPRO/DWG, full BIM, authenticated approvals, production SCADA, complete UI localization and LLM are not implemented or verified. Windows Setup EXE is unsigned. Qualified independent engineering, regulatory, protection and acceptance checks are essential before real-world use. Trademark clearance has not been established.

## License

[MIT](LICENSE) · Copyright 2026 Ercüment Çavuşoğlu.

