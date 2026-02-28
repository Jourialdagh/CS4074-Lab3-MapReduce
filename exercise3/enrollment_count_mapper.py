#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("student_id"):
        continue
    parts = line.split(",")
    if len(parts) >= 7:
        try:
            print(f"{parts[3]}\t1")
        except IndexError:
            continue
