#!/usr/bin/env python3
import sys

current_key = None
total_sales = 0.0

for line in sys.stdin:
    line = line.strip()
    try:
        key, value = line.split('\t', 1)
        value = float(value)
    except ValueError:
        continue
    if key == current_key:
        total_sales += value
    else:
        if current_key is not None:
            print(f"{current_key}\t{total_sales:.2f}")
        current_key = key
        total_sales = value

if current_key is not None:
    print(f"{current_key}\t{total_sales:.2f}")
