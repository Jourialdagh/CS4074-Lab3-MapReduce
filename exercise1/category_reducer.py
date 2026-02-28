#!/usr/bin/env python3
import sys

current_key = None
total_revenue = 0.0

for line in sys.stdin:
    line = line.strip()
    try:
        key, value = line.split('\t', 1)
        value = float(value)
    except ValueError:
        continue
    if key == current_key:
        total_revenue += value
    else:
        if current_key is not None:
            print(f"{current_key}\t{total_revenue:.2f}")
        current_key = key
        total_revenue = value

if current_key is not None:
    print(f"{current_key}\t{total_revenue:.2f}")
