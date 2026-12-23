#!/usr/bin/env python3

import sys


def shrink(text):
    print(text[:8])


def enlarge(text):
    while len(text) < 8:
        text += "Z"
    print(text)


def main():
    args = sys.argv[1:]
    if not args:
        print("none")
        return

    for arg in args:
        if len(arg) > 8:
            shrink(arg)
        elif len(arg) < 8:
            enlarge(arg)
        else:
            print(arg)


if __name__ == "__main__":
    main()