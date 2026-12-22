#!/usr/bin/env python
import re
import sys

if len(sys.argv) != 3 or not sys.argv[1]:
    print("none")
else:
    keyword = sys.argv[1]
    text = sys.argv[2]
    matches = re.findall(p/keyword/p, text)
    if len(matches) == 0:
        print("none")
    else:
        print(len(matches))