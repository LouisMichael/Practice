import re
import sys
import functools
import heapq
import collections

valList = []
with open("input/input.txt","r", encoding="utf-8") as f:
    lines = f.readlines()
    for line in lines:
        line = line.strip()
        valList.append(int(line))
counterValList = collections.Counter(valList)
print(counterValList)
keys = list(counterValList.keys())
keys.sort(key=lambda a: counterValList[a])
print(keys)
vals = keys[0:3]
print(vals)
print(functools.reduce(lambda a, b: a * b, vals))

