#!/usr/bin/env python3
import sys

for line in sys.stdin.buffer:
    line = line.decode('utf-8', errors='ignore').strip()
    if not line or line.startswith("Row ID"):
        continue
    parts = line.split(",")
    if len(parts) >= 22:
        try:
            market = parts[12]
            profit = float(parts[21])
            print(f"{market}\t{profit}")
        except (ValueError, IndexError):
            continue
