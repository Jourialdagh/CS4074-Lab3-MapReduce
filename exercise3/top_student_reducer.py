#!/usr/bin/env python3
import sys

current_dept = None
max_gpa = -1.0
top_students = []

for line in sys.stdin:
    line = line.strip()
    try:
        dept, rest = line.split('\t', 1)
        gpa_str, student = rest.split(',', 1)
        gpa = float(gpa_str)
    except ValueError:
        continue
    if dept == current_dept:
        if gpa > max_gpa:
            max_gpa = gpa
            top_students = [student]
        elif gpa == max_gpa:
            top_students.append(student)
    else:
        if current_dept is not None:
            print(f"{current_dept}\t{max_gpa:.1f}\t{', '.join(sorted(set(top_students)))}")
        current_dept = dept
        max_gpa = gpa
        top_students = [student]

if current_dept is not None:
    print(f"{current_dept}\t{max_gpa:.1f}\t{', '.join(sorted(set(top_students)))}")
