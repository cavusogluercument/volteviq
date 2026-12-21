# Volteviq Studio

**Electrical engineering design, quantity takeoff, progress payments and applied education.**

[Source code](https://github.com/cavusogluercument/volteviq) · [CI](https://github.com/cavusogluercument/volteviq/actions) · [Academy](docs/academy/) · [Examples](examples/)

> Development prototype (v0.5 development, not a verified release). Source availability does not imply tested or certified functionality.

## Türkçe — Proje hakkında

Volteviq; elektrik tesisatı, AG/OG şebeke, abone bağlantısı, metraj, keşif, yeşil defter, hakediş ve uygulamalı mühendislik eğitimi için geliştirilen açık kaynaklı bir yazılım prototipidir.

## Modules / Modüller

| Area | Source | Current scope |
|---|---|---|
| Project center | projects.py, app.py | SQLite project metadata / proje kayıtları |
| Design | design.py, symbols.py, layers.py, cad/index.html, dxf_export.py | Coordinate sketches, straight-line quantities, standalone SVG editor, basic ASCII DXF export |
| Grid | overhead.py, trench.py, core.py, grid_flow.py | Route, trench, sag and linearized radial flow screening |
| GIS | gis_route.py | Approximate geographic route lengths and GeoJSON export |
| Connect | connection.py | Preliminary cable screening |
| Transformer | transformer.py | Demand and rating screening |
| Building | building.py | Circuit schedules and route quantities |
| Light | lighting.py, street_lighting.py | Lumen method and preliminary pole layout |
| Panel | motor_panel.py | Motor load schedule |
| Power | compensation.py, earthing.py, fault.py | Reactive power, isolated rod resistance and three-phase fault screening |
| Automation | automation.py | PLC I/O inventory and module capacity planning |
| Backup power | backup_power.py | Preliminary UPS and generator steady-state sizing |
| EV charging | ev_charging.py | AC/DC charging demand and energy screening |
| Solar | solar.py | PV voltage screening and yield estimate |
| Cost | cost.py, catalog.py, ledger.py, final_account.py, takeoff.py | Drawing-to-estimate mapping, measurement ledger, payment reconciliation |
| Field | field_payment.py | Approved measurement to period payment integration |
| Reports | reports.py, xlsx_report.py, pdf_report.py | CSV, Excel, PDF |
| Academy | docs/academy/ | Turkish applied lessons |

## Quick start / Kurulum

Python 3.12 recommended.

```bash
git clone https://github.com/cavusogluercument/volteviq.git
cd volteviq
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the standalone CAD prototype in a browser using cad/index.html. The Streamlit UI and CAD prototype are separate; newer calculation engines are not yet integrated into the UI.

```bash
python -m unittest discover -s tests -v
```

Test source files and a CI workflow are present; passing results have not been independently verified for this update.

## Applied field cases / Saha senaryoları

21 synthetic examples of a planned 30: AG network, underground trench, OG overhead route, transformer, subscriber, apartment, office lighting, street lighting, motor panel, compensation, rooftop PV, earthing, short circuit, PLC pump station, backup power, EV charging, radial flow, GIS route, DXF route, drawing estimate, field payment. These are educational scenarios, not actual approved field projects.

## Academy / Eğitim

Sixteen Turkish lessons of a planned 20 cover building, indoor lighting, street lighting, motor panels, compensation, solar, earthing, short circuit, automation, backup power, EV charging, radial flow, GIS, DXF, quantity takeoff and field payment. Each explains concepts, formulas, assumptions, field workflow, common mistakes and exercises. In-app contextual lessons are planned.

## Roadmap / Yol haritası

- [x] Initial Python engines, example files and test source
- [x] Streamlit and standalone SVG CAD prototypes
- [x] CSV, XLSX and PDF report source
- [ ] Integrate calculation engines, drawings and project persistence
- [ ] Expand Academy and field examples
- [ ] DXF/GIS and verified interoperability
- [ ] Power flow, protection, photometry and detailed engineering checks
- [ ] Verified official price catalogs and regulatory rules
- [ ] CI validation, actual screenshots, desktop packaging and release

## Screenshots / Ekran görüntüleri

Actual application screenshots are pending. Concept illustrations are not represented as screenshots.

## Limitations / Sınırlar

Not certified engineering or statutory payment software. Official TEDAŞ/ÇŞİDB prices are not bundled; example prices are synthetic. TPRO proprietary interoperability is unverified. Engineering and regulatory compliance, protection, lightning safety and official approvals require independent qualified review. No license is asserted here; check repository licensing before reuse.

### Project scheduling
` schedule.py ` implements finish-to-start critical path scheduling. See [field example](examples/field_project_schedule.json) and [Turkish lesson](docs/academy/17-schedule-tr.md). Calendar and resource scheduling are not implemented.

### Inventory planning
`inventory.py` calculates purchase requirements from estimate quantities, available stock, reservations, incoming deliveries and safety stock. [Example](examples/field_inventory.json) · [Turkish lesson](docs/academy/18-inventory-tr.md). Persistent stock transactions and procurement approvals are not implemented.

### Tender preparation
`tender.py` provides illustrative unit cost analysis and bid totals. [Example](examples/field_tender.json) · [Turkish lesson](docs/academy/19-tender-tr.md). No official procurement or tax compliance is asserted.

### Explainable engineering advisor
`advisor.py` checks geometric connectivity and user-defined span limits with explanations. [Example](examples/field_network_review.json) · [Turkish lesson](docs/academy/20-advisor-tr.md). Rule-based only; no generative AI or compliance certification.

### 3D route quantities
`bim_route.py` calculates straight-segment 3D centerline quantities in metres. [Factory example](examples/field_bim_factory.json) · [Turkish lesson](docs/academy/21-bim-tr.md). IFC and solid modeling are not implemented.

### Offline telemetry screening
`telemetry.py` estimates energy from timestamped power samples and flags voltage, current and data gaps. [Example](examples/field_telemetry.json) · [Turkish lesson](docs/academy/22-telemetry-tr.md). No live SCADA, device control or billing-grade measurement.

### Local workspace revisions
`workspace.py` provides SQLite revision storage, caller-supplied role checks, optimistic concurrency and local backups. [Example](examples/field_workspace.json) · [Turkish lesson](docs/academy/23-workspace-tr.md). No authentication or hosted cloud service is implemented.

### Project import validation
`project_validation.py` checks bounded JSON imports and network schemas. [Example](examples/field_validation.json) · [Turkish lesson](docs/academy/24-validation-tr.md). Not a security audit or engineering certification.

### Integrated engineering workflow
`integrated.py` connects drawing takeoff, procurement planning and approved field payment. [Example](examples/field_integrated_project.json) · [Turkish lesson](docs/academy/25-integrated-tr.md). Final account and shared UI integration remain pending.

### Studio integration
The Streamlit sidebar now includes integrated project, advisor, telemetry, 3D quantities and tender pages with editable example JSON and downloadable results. This is a preliminary interface, not a finished CAD workstation.

### CAD editor improvements
Standalone `cad/index.html` now includes JSON import/export, undo/redo, layer assignment, node type labels and segment dimensions. Browser testing and DXF UI integration remain pending.

### Guided learning
Studio includes three user levels, manual project preparation checklists and an Academy reader for numbered Turkish lessons. User levels currently affect guidance only, not engineering algorithms or permissions.

### Quality checks
CI includes Python syntax compilation, unit tests and Streamlit smoke tests for the project guide, Academy and integrated calculation page. Browser CAD tests and independent engineering verification remain pending.

### Real application screenshots
The Application screenshots workflow launches Studio and captures 15 pages plus the standalone CAD editor using Chromium. Download the PNG artifact from Actions after a successful run. Images are not yet verified or committed to the gallery.

## Documentation / Dokümantasyon
- [Türkçe kullanım kılavuzu](docs/USER_GUIDE_TR.md)
- [English user guide](docs/USER_GUIDE_EN.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Engineering reference](docs/ENGINEERING_REFERENCE.md)
- [Contributing](CONTRIBUTING.md)
- [Academy](docs/academy/)

### Windows installation
Extract the source ZIP to a permanent folder, install Python 3.12 with the Python launcher, and run `install.ps1` in PowerShell after reviewing it. Use the desktop shortcut or `start.cmd`. Internet is required for dependencies. Windows CI packages the source after tests; this is not a standalone EXE/MSI installer.

## Beta release candidate
Version 0.9.0-beta.1 is a release candidate, not a published stable release. See [CHANGELOG](CHANGELOG.md) and [release checklist](docs/RELEASE_CHECKLIST.md). [Successful screenshot workflow](https://github.com/cavusogluercument/volteviq/actions/runs/50707615479) provides the capture artifact; gallery verification is pending.

## Verified build artifacts
- [Windows source distribution — successful CI](https://github.com/cavusogluercument/volteviq/actions/runs/50707935693)
- [Chromium screenshot archive — successful capture](https://github.com/cavusogluercument/volteviq/actions/runs/50707615479)
- [Python and Streamlit tests — successful CI](https://github.com/cavusogluercument/volteviq/actions/runs/50707935722)
Artifacts are available on the run pages while retained by GitHub. Windows installation and individual image inspection remain unverified.

### Single-line diagram prototype
`single_line.single_line(nodes, edges, source)` generates an SVG block diagram of a connected radial network, with escaped node and cable labels. It is a preliminary topology view, not an IEC symbol library or approved electrical drawing. Studio integration and browser verification are pending.

### Electrical symbols
Twelve conceptual SVG symbols are available in `electrical_symbols.py` and used for recognized node types in the radial diagram. These are not verified IEC symbols; connector alignment and browser rendering require further validation.

### AG/OG Designer
A new Studio workspace combines editable node/edge tables, coordinate route preview, radial SVG diagram, cable quantities and JSON/DXF exports. It is a prototype, not TPRO file compatibility or a full graphical network editor. Runtime verification pending.

### Subscriber connection designer
Studio provides subscriber type, demand, phase, voltage, power factor, route length and editable cable candidate inputs, preliminary sizing, formula explanation, conceptual SVG and JSON report. Synthetic cable data must be replaced with verified installation-specific data. Protection and utility approval are not implemented.

## Brand transition
Volteviq is the new product name. The repository is now `volteviq`; history is preserved. Trademark clearance is pending.

### Volteviq Building Designer
Editable residential circuit schedule with installed power, current, point counts, cable route quantities, formula explanations and CSV/JSON exports. The example is synthetic. Architectural CAD placement, protection sizing and official compliance are not implemented. Runtime verification pending.

### Volteviq Panel Designer
Editable MCC motor schedule, aggregate active/reactive/apparent power, balanced line current, theoretical compensation and CSV/JSON export. Assumes simultaneous balanced sinusoidal inductive loads. No component sizing, panel layout, starting or protection coordination; runtime verification pending.

### Volteviq GIS
Editable WGS84 route points, map markers, spherical segment distances and GeoJSON/KML line exports. No interactive map drawing, survey-grade measurements, terrain or TPRO import. Runtime and export tests pending verification.

### Volteviq Quantity Takeoff
Editable drawing geometry, validated network JSON upload, cable allowance, node counts, user price mapping and CSV/JSON reports. Trench and conduit quantities are not automatically inferred. Runtime verification pending.

### Volteviq Cost & Estimation
User CSV price catalog, takeoff JSON import, unit matching, VAT, unit cost analysis and CSV/XLSX/JSON estimate exports. Official catalogues and estimate PDF export are not bundled; tests pending verification.

### Volteviq Progress Payment
Estimate JSON import, editable field measurements, approved-only payment calculation, period totals, VAT/deduction and CSV/XLSX/PDF/JSON exports. Approval references are self-reported, not authenticated. No statutory payment certificate, automatic final account integration or runtime verification yet.

### Volteviq Field Projects
Integrated geometry, estimate, procurement, approved period payment and provisional gross reconciliation. See [Academy lesson 26](docs/academy/26-field-project-tr.md). Synthetic data only; electrical design validation and final acceptance are separate. Tests pending verification.

### Application screenshots
[25-image capture index](docs/SCREENSHOTS.md) · [Screenshot workflow and artifacts](https://github.com/cavusogluercument/volteviq/actions/workflows/screenshots.yml). Expanded capture pending verification; images are not yet committed to the repository.

## Release candidate preparation
Source version: `1.0.0-rc.1`. [Release notes and gates](docs/RELEASE_RC1.md). No stable release or certification is claimed. Repository slug is `volteviq`.

## Verified CI artifacts
- [Python tests — passed](https://github.com/cavusogluercument/volteviq/actions/runs/50712270062)
- [Windows source distribution — passed](https://github.com/cavusogluercument/volteviq/actions/runs/50712270073/artifacts/17401046625)
- [Expanded screenshot archive — passed](https://github.com/cavusogluercument/volteviq/actions/runs/50712181941/artifacts/17401146037) (earlier commit; individual images not inspected or committed).

## v1.0.0-rc.2
Adds a bilingual five-question Academy quiz with scoring and explanations, and a rule-based engineering review page. 26 Studio pages plus standalone CAD. Screenshot workflow targets 27 images; new run verification pending. Full UI translation, LLM, official catalogs, TPRO import, standalone EXE and production certification remain outstanding. Earlier stages 53–63 were design prototypes, not integrated implementations.
