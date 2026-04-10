# O*NET Database Files

This directory holds O*NET database files used for DWA-based occupation analysis.

## Setup

### Option 1: Automated download

```bash
pip install openpyxl pandas
python download_onet.py
```

By default this downloads O\*NET 30.2. To use a different version:

```bash
python download_onet.py --version 30.0
```

### Option 2: Manual download

1. Go to https://www.onetcenter.org/database.html#individual-files
2. Download these files into this directory:
   - **DWA Reference.xlsx** — core DWA definitions with GWA/IWA mappings
   - **Task to DWA.xlsx** — maps DWAs to task statements and occupations
   - **Occupation Data.xlsx** — occupation titles, SOC codes, descriptions
   - **Task Statements.xlsx** — task statement text (enriches DWA context)
   - **Knowledge.xlsx** — knowledge requirements per occupation
   - **Skills.xlsx** — skill requirements per occupation
   - **Abilities.xlsx** — ability requirements per occupation

## Validation

```bash
python load_onet.py            # check all files exist and load correctly
python load_onet.py --summary  # print column names and row counts
```

## File Roles

| File | Role in Study |
|------|---------------|
| DWA Reference | Core scoring unit — each DWA is a discrete work activity |
| Task to DWA | Links DWAs to tasks and occupations (O\*NET-SOC codes) |
| Occupation Data | Occupation metadata (titles, SOC codes, descriptions) |
| Task Statements | Full task text that enriches DWA context |
| Knowledge | Friction intensity calibration — knowledge demands |
| Skills | Friction intensity calibration — skill demands |
| Abilities | Friction intensity calibration — ability demands |

## License

O\*NET database content is available under the
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) license.

The `.xlsx` files are excluded from git via `.gitignore`.
