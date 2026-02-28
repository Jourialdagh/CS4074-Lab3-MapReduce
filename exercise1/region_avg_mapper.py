#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("order_id"):
        continue
    parts = line.split(",")
    if len(parts) >= 7:
        try:
            region = parts[3]
            total = float(parts[6])
            print(f"{region}\t{total}")
        except (ValueError, IndexError):
            continue
