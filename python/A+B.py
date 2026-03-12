for i in range(int(input())):
    a, b = map(int, input().split())
    print(f"Case #{i+1}: {a} + {b} = {a+b}")

#############

import sys
while True:
    a = sum(map(int, input().split()))
    if a == 0:
        sys.exit()
    print(a)

#############
try:
    while True:
        print(sum(map(int, input().split())))
except:
    pass