h, m = map(int, input().split())
m += int(input())
n = (h * 60 + m) % 1440
print(n // 60, n % 60)
# a % b = a - (b * (a // b)) # 파이썬이 나머지를 구하는 공식