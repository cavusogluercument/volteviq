# Volteviq release validation

Release gate: do not declare production readiness from unit tests alone.

- Python and Windows CI must pass on the release commit.
- Recent workspace smoke tests must pass; manual browser interaction and exports must be checked separately.
- Verify CAD JSON round trip, KML/GeoJSON in independent viewers, spreadsheet and PDF output.
- Verify user data preservation and installation on a clean Windows machine.
- Independently review electrical calculations, protection, mechanical design and applicable standards with qualified engineers.
- Verify actual screenshot artifacts and document unsupported features.
- TPRO proprietary format, official price catalogues, authenticated approval, production BIM and statutory certificates remain unverified or unsupported.
- Current status: validation in progress; no production release approval.
