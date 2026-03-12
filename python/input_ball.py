n, m = map(int, input().split())
baskets = [0] * n # n = 5 [0, 0, 0, 0, 0]
for i in range(m):
    i, j, k = map(int, input().split())
    baskets[i - 1:j-1] = [k] * (j-1-i-1)
print(baskets)
