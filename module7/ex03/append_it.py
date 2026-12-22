#!/usr/bin/env python
import sys

params = sys.argv[1:]

if len(params) == 0:
    print("none")
else:
    for param in params:
        if param.find("ism", max(0, len(param) - 3)) != -1:
            continue
        print(f"{param}ism")