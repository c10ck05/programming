# a, b, c = map(int, input().split())
# if a == b and a == c:
#     print(10000 + a * 1000)
# elif a == b or a == c:
#     print(1000 + a * 100)
# elif b == c:
#     print(1000 + b * 100)
# else:
#     print(max([a, b, c]) * 100)

a, b, c = sorted(map(int, input().split()))
if a == c:
    print(10000 + a * 1000)
elif b == a or b == c:
    print(1000 + b * 100)
else:
    print(c * 100)