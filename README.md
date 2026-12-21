# Voltrivex Studio

Electrical engineering design and progress-payment automation toolkit.

**Development status:** v0.5 development — preliminary Python calculation and reporting modules. The desktop/CAD interface and screenshots have not yet been uploaded.

## Implemented source modules

| Module | Purpose |
|---|---|
| core.py | Current, voltage drop, sag and basic payment |
| cost.py | Itemized estimates and progress payments |
| catalog.py | User-supplied CSV price catalog |
| ledger.py | Period-based measurement ledger |
| final_account.py | Final account reconciliation |
| reports.py | CSV reporting |
| xlsx_report.py | Excel reporting |

## Installation and testing

```bash
git clone https://github.com/cavusogluercument/voltrivex.git
cd voltrivex
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

[GitHub Actions](https://github.com/cavusogluercument/voltrivex/actions)

## Türkçe

Voltrivex elektrik mühendisliği, metraj, keşif, yeşil defter, hakediş ve kesin hesap işlemleri için geliştirilen bir prototiptir. CSV ve Excel rapor motorları kaynak kod olarak mevcuttur.

Örnek pozlar `examples/unit_prices.csv` dosyasındadır; resmî TEDAŞ fiyatları değildir.

## Roadmap / Yol haritası

- [ ] CAD and grid interface upload
- [ ] Real screenshots and UI integration
- [ ] PDF reports
- [ ] Official catalog integration
- [ ] GIS, simulation and desktop packaging
- [ ] Engineering and regulatory validation

## Limitations

Preliminary calculations only; not certified engineering or statutory payment software. TPRO interoperability is not verified. Tax and deduction percentages are generic. Test results must be checked in CI before release.
