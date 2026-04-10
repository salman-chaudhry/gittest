#!/usr/bin/env python3
"""
Download O*NET Database files needed for DWA-based occupation analysis.

Usage:
    python download_onet.py [--version VERSION]

Downloads the following files from the O*NET Resource Center:
  - DWA Reference.xlsx          (core DWA definitions with GWA/IWA mappings)
  - Task to DWA.xlsx            (maps DWAs to task statements and occupations)
  - Occupation Data.xlsx        (titles, SOC codes, descriptions)
  - Task Statements.xlsx        (enriches DWA context)
  - Knowledge.xlsx              (knowledge requirements per occupation)
  - Skills.xlsx                 (skill requirements per occupation)
  - Abilities.xlsx              (ability requirements per occupation)

Source: https://www.onetcenter.org/database.html#individual-files
License: Creative Commons Attribution 4.0 International (CC BY 4.0)
"""

import argparse
import os
import sys
import time
import urllib.request
import urllib.error

ONET_VERSION = "30.2"

BASE_URL_TEMPLATE = (
    "https://www.onetcenter.org/dl_files/database/db_{version}_excel/{filename}"
)

FILES = [
    "DWA Reference.xlsx",
    "Task to DWA.xlsx",
    "Occupation Data.xlsx",
    "Task Statements.xlsx",
    "Knowledge.xlsx",
    "Skills.xlsx",
    "Abilities.xlsx",
]


def version_to_path(version: str) -> str:
    """Convert version string like '30.2' to URL path segment like '30_2'."""
    return version.replace(".", "_")


def download_file(url: str, dest: str, retries: int = 3) -> bool:
    """Download a file with retry logic and progress indication."""
    req = urllib.request.Request(url)
    req.add_header(
        "User-Agent",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    )

    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                content = response.read()
                with open(dest, "wb") as f:
                    f.write(content)
                size_kb = len(content) / 1024
                print(f"  Downloaded ({size_kb:.0f} KB)")
                return True
        except urllib.error.HTTPError as e:
            print(f"  HTTP error {e.code}: {e.reason}")
            if e.code == 404:
                print(f"  File not found at {url}")
                return False
        except Exception as e:
            print(f"  Attempt {attempt}/{retries} failed: {e}")
            if attempt < retries:
                wait = 2 ** attempt
                print(f"  Retrying in {wait}s...")
                time.sleep(wait)

    return False


def main():
    parser = argparse.ArgumentParser(
        description="Download O*NET database files for DWA analysis."
    )
    parser.add_argument(
        "--version",
        default=ONET_VERSION,
        help=f"O*NET database version (default: {ONET_VERSION})",
    )
    parser.add_argument(
        "--output-dir",
        default=os.path.dirname(os.path.abspath(__file__)),
        help="Directory to save files (default: script directory)",
    )
    args = parser.parse_args()

    version_path = version_to_path(args.version)
    output_dir = args.output_dir
    os.makedirs(output_dir, exist_ok=True)

    print(f"O*NET Database Downloader")
    print(f"Version: {args.version}")
    print(f"Output:  {output_dir}")
    print(f"Files:   {len(FILES)}")
    print()

    succeeded = []
    failed = []

    for filename in FILES:
        dest = os.path.join(output_dir, filename)
        if os.path.exists(dest):
            size_kb = os.path.getsize(dest) / 1024
            print(f"[SKIP] {filename} (already exists, {size_kb:.0f} KB)")
            succeeded.append(filename)
            continue

        url = BASE_URL_TEMPLATE.format(
            version=version_path,
            filename=urllib.request.quote(filename),
        )
        print(f"[GET]  {filename}")
        print(f"       {url}")

        if download_file(url, dest):
            succeeded.append(filename)
        else:
            failed.append(filename)

    print()
    print(f"Results: {len(succeeded)} succeeded, {len(failed)} failed")

    if failed:
        print(f"\nFailed files:")
        for f in failed:
            print(f"  - {f}")
        print(
            f"\nTip: Visit https://www.onetcenter.org/database.html#individual-files"
        )
        print(f"     and download these files manually to: {output_dir}")
        sys.exit(1)
    else:
        print("\nAll files downloaded successfully!")
        print(f"\nFiles saved to: {output_dir}")


if __name__ == "__main__":
    main()
