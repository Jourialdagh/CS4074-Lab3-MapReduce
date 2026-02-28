#!/usr/bin/env python3
import sys

GRADE_MAP = {"A+":4.0,"A":4.0,"B+":3.5,"B":3.0,"C+":2.5,"C":2.0,"D":1.0,"F":0.0}

for line in sys.stdin:
    line = line.strip()
    if not line or line.startswith("student_id"):
        continue
    parts = line.split(",")
    if len(parts) >= 7:
        try:
            dept = parts[2]
            gpa = GRADE_MAP.get(parts[6].strip())
            if gpa is None:
                continue
            print(f"{dept}\t{gpa}")
        except IndexError:
            continue
