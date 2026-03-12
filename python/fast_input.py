# for i in range(int(input())):
#     print(sum(map(int, input().split())))
import sys

data = map(int, sys.stdin.read().split())
t = next(data)

for a in data:
    b = next(data)
    print(a + b)