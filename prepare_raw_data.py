# -*- coding: utf-8 -*-
"""
Created on Fri Sep 26 15:45:25 2025

@author: user
"""

#!/usr/bin/env python3
"""
Very small helper to prepare data/raw/ with minimal provenance files.

Usage:
  python scripts/prepare_raw_data_simple.py /path/to/power_plant_gas_emissions.csv

Options:
  --outdir DIR     (default: data/raw)
  --name NAME      (default: power_plant_gas_emissions.csv)
  --force          overwrite if file exists
  --gitignore      append outdir to .gitignore if not present
"""
import sys
import os
import shutil
import hashlib
import json
import datetime
import csv
import argparse

def compute_sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def inspect_csv(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = sum(1 for _ in reader)
    return rows, header

def main():
    p = argparse.ArgumentParser()
    p.add_argument("src", help="local path to original CSV (required)")
    p.add_argument("--outdir", default="data/raw", help="where to put files (default data/raw)")
    p.add_argument("--name", default="power_plant_gas_emissions.csv", help="filename to use in outdir")
    p.add_argument("--force", action="store_true", help="overwrite if exists")
    p.add_argument("--gitignore", action="store_true", help="append outdir to .gitignore")
    args = p.parse_args()

    if not os.path.exists(args.src):
        print("Source file not found:", args.src); sys.exit(2)

    os.makedirs(args.outdir, exist_ok=True)
    dest = os.path.join(args.outdir, args.name)

    if os.path.exists(dest) and not args.force:
        print(f"{dest} already exists. Use --force to overwrite."); sys.exit(3)

    shutil.copy2(args.src, dest)
    sha = compute_sha256(dest)
    rows, cols = inspect_csv(dest)

    # checksums.txt
    with open(os.path.join(args.outdir, "checksums.txt"), "w", encoding="utf-8") as f:
        f.write(f"{sha}  {args.name}\n")

    # metadata.json
    metadata = {
        "source_url": None,
        "date_acquired": datetime.date.today().isoformat(),
        "sha256": sha,
        "rows": rows,
        "columns": cols,
        "notes": "Original dataset, do not modify"
    }
    with open(os.path.join(args.outdir, "metadata.json"), "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)

    # README.md (minimal)
    with open(os.path.join(args.outdir, "README.md"), "w", encoding="utf-8") as f:
        f.write(f"# raw data\n\nFile: `{args.name}`\n\nDate acquired: {metadata['date_acquired']}\nSHA256: `{sha}`\n\nDo not edit these files.\n")

    # optionally append to .gitignore
    if args.gitignore:
        gi = ".gitignore"
        entry = args.outdir.rstrip("/") + "/"
        if os.path.exists(gi):
            with open(gi, "r", encoding="utf-8") as f:
                text = f.read()
            if entry not in text:
                with open(gi, "a", encoding="utf-8") as f:
                    f.write("\n# ignore raw data\n" + entry + "\n")
        else:
            with open(gi, "w", encoding="utf-8") as f:
                f.write(entry + "\n")

    print("Done. Written to:", args.outdir)
    print(" - file:", dest)
    print(" - checksums.txt, metadata.json, README.md")

if __name__ == "__main__":
    main()
