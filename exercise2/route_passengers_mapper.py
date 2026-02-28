#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("trip_id"):
        continue
    parts = line.split(",")
    if len(parts) >= 7:
        try:
            route = f"{parts[2]}->{parts[3]}"
            passengers = int(parts[5])
            print(f"{route}\t{passengers}")
        except (ValueError, IndexError):
            continue
