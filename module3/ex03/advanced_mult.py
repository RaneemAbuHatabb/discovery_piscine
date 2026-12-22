#!/usr/bin/env python
number = 0

while number <= 10:
    print("Table of", number, ":", end=" ")

    i = 0
    while i <= 10:
        print(number * i, end=" ")
        i += 1

    print()
    number += 1
