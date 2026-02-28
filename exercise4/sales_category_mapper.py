#!/usr/bin/env python3
import sys

for line in sys.stdin.buffer:
    line = line.decode('utf-8', errors='ignore').strip()
    if not line or line.startswith("Row ID"):
        continue
    parts = line.split(",")
    if len(parts) >= 22:
        try:
            category = parts[15]
            sales = float(parts[18])
            print(f"{category}\t{sales}")
        except (ValueError, IndexError):
            continue
