#!/usr/bin/env python3
import sys

current_key = None
count = 0

for line in sys.stdin:
    line = line.strip()
    try:
        key, value = line.split('\t', 1)
        value = int(value)
    except ValueError:
        continue
    if key == current_key:
        count += value
    else:
        if current_key is not None:
            print(f"{current_key}\t{count}")
        current_key = key
        count = value

if current_key is not None:
    print(f"{current_key}\t{count}")
