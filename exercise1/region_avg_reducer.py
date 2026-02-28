#!/usr/bin/env python3
import sys

current_key = None
total_sum = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    try:
        key, value = line.split('\t', 1)
        value = float(value)
    except ValueError:
        continue
    if key == current_key:
        total_sum += value
        count += 1
    else:
        if current_key is not None:
            print(f"{current_key}\t{total_sum/count:.2f}")
        current_key = key
        total_sum = value
        count = 1

if current_key is not None:
    print(f"{current_key}\t{total_sum/count:.2f}")
