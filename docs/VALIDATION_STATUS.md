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

## Verified CI evidence
- RC source commit `091a641bc17965c995ab7c5faed792b069742249`: Python run 50712270062 and Windows run 50712270073 succeeded.
- Expanded screenshot run 50712181941 succeeded on earlier commit bdbdabe058f21c25adba25702f31a5f3f64b0033; artifact 17401146037 exists. Individual PNG contents have not been inspected.
- Windows source distribution artifact 17401046625 exists; clean installation remains unverified.
