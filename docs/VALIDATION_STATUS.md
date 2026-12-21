# RC4 validation status

- 123 local unit/UI tests passed; 13 fixed benchmark cases passed.
- Full release gates: see Actions. No claim of independent certification.
- See [commercial readiness](COMMERCIAL_READINESS.md) and [external reviewer dossier](INDEPENDENT_ACCEPTANCE.md).

# Validation status

Volteviq is a release candidate. Passing software tests does not certify design
results, field measurements or statutory payment calculations.

## Verified baseline
- RC2 source commit `8d2abf9486fdf26ea745bfa3d6d59448685283d7`: [Python CI](https://github.com/cavusogluercument/volteviq/actions/runs/50713886411) and [Windows CI](https://github.com/cavusogluercument/volteviq/actions/runs/50713886430) succeeded.
- RC2 [Chromium capture](https://github.com/cavusogluercument/volteviq/actions/runs/50713866524) yielded 27 PNG images, downloaded and visually reviewed. Legacy branding in CAD and Academy was identified and corrected in RC3.
- RC3 local Python/Streamlit suite: 111 tests passed.
- RC3 local Chromium browser capture: all 26 Studio workspaces and standalone CAD captured; calculation examples, quiz submission, CAD draw, undo/redo and JSON import/export checks passed. [Gallery](SCREENSHOTS.md).

## Candidate release gates
The publish workflow requires passing Linux and Windows tests and the browser
capture including CAD drawing/import/export/undo checks before it creates a
prerelease. See [Actions](https://github.com/cavusogluercument/volteviq/actions)
for current results.

## Published RC3 evidence
- Release source commit `c6cdd90b83fcf2c6f54d558c802a19cb088c02a8`.
- [Python tests](https://github.com/cavusogluercument/volteviq/actions/runs/50715175804): 111 tests passed.
- [Windows distribution](https://github.com/cavusogluercument/volteviq/actions/runs/50715175774): passed; the downloaded source ZIP was inspected for integrity, version, installation scripts and 27 PNGs.
- [Screenshot CI](https://github.com/cavusogluercument/volteviq/actions/runs/50715175724): passed.
- [Release gates](https://github.com/cavusogluercument/volteviq/actions/runs/50715175752): Linux, Windows, browser and publish all succeeded.
- [Released prerelease v1.0.0-rc.3](https://github.com/cavusogluercument/volteviq/releases/tag/v1.0.0-rc.3) includes source ZIP, screenshot ZIP and SHA256SUMS.txt.

## Not verified / external acceptance
- Clean Windows installation, signed standalone executable, complete accessibility and internationalization.
- Independent electrical engineering/protection/regulatory review and official pricing.
- TPRO/DWG, full BIM, authenticated approval and live SCADA.
- Independent GIS/engineering software interoperability and formal site acceptance.

No stable or production-ready designation is claimed.

