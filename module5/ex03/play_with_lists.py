#!/usr/bin/env python
Original_list = [2, 8, 9, 48, 8, 22, -12, 2]
New_set = {num + 2 for num in Original_list if num > 5}
print(Original_list)
print(New_set)