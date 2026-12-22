#!/usr/bin/env python
print("Enter a number less than 25:")
number = int(input())

if number > 25:
  print("Error")
else:
  while number <= 25:
   print(number)

   number += 1
   