#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("trip_id"):
        continue
    parts = line.split(",")
    if len(parts) >= 7:
        try:
            date = parts[1]
            duration = int(parts[6])
            print(f"{date}\t{duration}")
        except (ValueError, IndexError):
            continue
