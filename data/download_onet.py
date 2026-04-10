#!/usr/bin/env python3
"""
Download O*NET database individual Excel files needed for the study.

Source: https://www.onetcenter.org/database.html#individual-files
Database version: 30.2 (latest as of 2025)

Usage:
    python download_onet.py

Files are saved to the 'onet/' subdirectory.
"""

import os
import sys
import requests

# O*NET 30.2 database - individual Excel files
BASE_URL = "https://www.onetcenter.org/dl_files/database/db_30_2_excel"

FILES = {
    "DWA Reference.xlsx": "Detailed Work Activities reference data",
    "Task to DWA.xlsx": "Mapping of tasks to Detailed Work Activities",
    "Occupation Data.xlsx": "Occupation titles, SOC codes, descriptions",
    "Task Statements.xlsx": "Task statements for occupations",
    "Knowledge.xlsx": "Knowledge requirements by occupation",
    "Skills.xlsx": "Skills requirements by occupation",
    "Abilities.xlsx": "Abilities requirements by occupation",
}

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "onet")


def download_file(filename, description):
    url = f"{BASE_URL}/{requests.utils.quote(filename)}"
    output_path = os.path.join(OUTPUT_DIR, filename)

    if os.path.exists(output_path):
        print(f"  [SKIP] {filename} already exists")
        return True

    print(f"  Downloading {filename} ({description})...")
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        with open(output_path, "wb") as f:
            f.write(resp.content)
        size_kb = len(resp.content) / 1024
        print(f"  [OK]   {filename} ({size_kb:.1f} KB)")
        return True
    except requests.exceptions.HTTPError as e:
        print(f"  [FAIL] {filename}: HTTP {e.response.status_code}")
        return False
    except Exception as e:
        print(f"  [FAIL] {filename}: {e}")
        return False


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print(f"Downloading O*NET 30.2 individual Excel files to: {OUTPUT_DIR}\n")

    success = 0
    for filename, description in FILES.items():
        if download_file(filename, description):
            success += 1

    print(f"\nDone: {success}/{len(FILES)} files downloaded successfully.")

    if success < len(FILES):
        print("\nIf downloads fail, you can manually download from:")
        print("  https://www.onetcenter.org/database.html#individual-files")
        print(f"  Place .xlsx files in: {OUTPUT_DIR}")
        sys.exit(1)


if __name__ == "__main__":
    main()
