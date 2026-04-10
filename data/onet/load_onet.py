#!/usr/bin/env python3
"""
Load and validate O*NET database files for DWA-based occupation analysis.

Usage:
    python load_onet.py              # validate all files exist and load correctly
    python load_onet.py --summary    # print summary statistics for each file

Expects the following .xlsx files in the same directory as this script:
  - DWA Reference.xlsx
  - Task to DWA.xlsx
  - Occupation Data.xlsx
  - Task Statements.xlsx
  - Knowledge.xlsx
  - Skills.xlsx
  - Abilities.xlsx

Requires: openpyxl, pandas
    pip install openpyxl pandas
"""

import argparse
import os
import sys

try:
    import pandas as pd
except ImportError:
    print("Error: pandas is required. Install with: pip install pandas openpyxl")
    sys.exit(1)

DATA_DIR = os.path.dirname(os.path.abspath(__file__))

EXPECTED_FILES = {
    "DWA Reference.xlsx": {
        "description": "Core DWA definitions with GWA/IWA mappings",
        "key_columns": ["DWA ID", "DWA Title"],
    },
    "Task to DWA.xlsx": {
        "description": "Maps DWAs to task statements and O*NET-SOC occupations",
        "key_columns": ["O*NET-SOC Code", "Task ID", "DWA ID"],
    },
    "Occupation Data.xlsx": {
        "description": "Occupation titles, SOC codes, and descriptions",
        "key_columns": ["O*NET-SOC Code", "Title"],
    },
    "Task Statements.xlsx": {
        "description": "Task statement text for each occupation",
        "key_columns": ["O*NET-SOC Code", "Task ID", "Task"],
    },
    "Knowledge.xlsx": {
        "description": "Knowledge requirements per occupation",
        "key_columns": ["O*NET-SOC Code", "Element Name", "Scale ID", "Data Value"],
    },
    "Skills.xlsx": {
        "description": "Skill requirements per occupation",
        "key_columns": ["O*NET-SOC Code", "Element Name", "Scale ID", "Data Value"],
    },
    "Abilities.xlsx": {
        "description": "Ability requirements per occupation",
        "key_columns": ["O*NET-SOC Code", "Element Name", "Scale ID", "Data Value"],
    },
}


def load_file(filename: str) -> pd.DataFrame | None:
    """Load an Excel file and return a DataFrame, or None on failure."""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return None
    try:
        return pd.read_excel(filepath, engine="openpyxl")
    except Exception as e:
        print(f"  Error loading {filename}: {e}")
        return None


def validate_file(filename: str, df: pd.DataFrame, spec: dict) -> list[str]:
    """Check that expected columns exist. Returns list of issues."""
    issues = []
    for col in spec["key_columns"]:
        if col not in df.columns:
            issues.append(f"Missing expected column: '{col}'")
    if df.empty:
        issues.append("File is empty (0 rows)")
    return issues


def main():
    parser = argparse.ArgumentParser(
        description="Load and validate O*NET database files."
    )
    parser.add_argument(
        "--summary", action="store_true", help="Print summary statistics"
    )
    parser.add_argument(
        "--data-dir",
        default=DATA_DIR,
        help=f"Directory containing .xlsx files (default: {DATA_DIR})",
    )
    args = parser.parse_args()

    data_dir = args.data_dir
    all_ok = True
    datasets = {}

    print(f"O*NET Database Validator")
    print(f"Data directory: {data_dir}")
    print()

    for filename, spec in EXPECTED_FILES.items():
        filepath = os.path.join(data_dir, filename)
        label = filename.replace(".xlsx", "")

        if not os.path.exists(filepath):
            print(f"[MISSING] {label}")
            print(f"          {spec['description']}")
            all_ok = False
            continue

        df = load_file(filename)
        if df is None:
            print(f"[ERROR]   {label} - failed to load")
            all_ok = False
            continue

        issues = validate_file(filename, df, spec)
        if issues:
            print(f"[WARN]    {label}")
            for issue in issues:
                print(f"          {issue}")
            all_ok = False
        else:
            size_kb = os.path.getsize(filepath) / 1024
            print(f"[OK]      {label} ({len(df):,} rows, {len(df.columns)} cols, {size_kb:.0f} KB)")

        datasets[filename] = df

        if args.summary and df is not None:
            print(f"          Columns: {', '.join(df.columns.tolist())}")
            print()

    print()
    if all_ok:
        print("All files validated successfully!")
    else:
        missing = [
            f for f in EXPECTED_FILES
            if not os.path.exists(os.path.join(data_dir, f))
        ]
        if missing:
            print(f"{len(missing)} file(s) missing. Run download_onet.py first,")
            print(f"or download manually from:")
            print(f"  https://www.onetcenter.org/database.html#individual-files")

    return datasets


if __name__ == "__main__":
    main()
