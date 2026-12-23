#!/usr/bin/env python3


def add_one(number):
    number += 1
    return number


def main():
    value = 42
    print(value)
    add_one(value)
    print(value)


if __name__ == "__main__":
    main()