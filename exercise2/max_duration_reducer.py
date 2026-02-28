#!/usr/bin/env python3
import sys

current_key = None
max_dur = 0

for line in sys.stdin:
    line = line.strip()
    try:
        key, value = line.split('\t', 1)
        value = int(value)
    except ValueError:
        continue
    if key == current_key:
        max_dur = max(max_dur, value)
    else:
        if current_key is not None:
            print(f"{current_key}\t{max_dur}")
        current_key = key
        max_dur = value

if current_key is not None:
    print(f"{current_key}\t{max_dur}")
