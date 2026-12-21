# Architecture
Studio: app.py (Streamlit navigation), studio_modules.py (example adapters), smart_ui.py (guides and lessons).
CAD: cad/index.html (standalone SVG editor, JSON exchange).
Engineering: core.py and domain-specific pure calculation modules.
Cost pipeline: design → takeoff → inventory and field_payment → ledger → cost. final_account is separate.
Persistence: projects.py stores project metadata; workspace.py provides separate local revisions and role checks. Neither provides authenticated cloud service.
Exports: reports.py, xlsx_report.py, pdf_report.py, dxf_export.py.
Quality: unittest, Streamlit AppTest, GitHub Actions, Playwright screenshot workflow.
Data boundaries: synthetic examples and user-supplied prices; no official price feed. No automatic CAD/Studio synchronization.
