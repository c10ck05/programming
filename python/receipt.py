receipt = int(input())
total_cost = 0
product = []
for i in range(int(input())):
    a, b = map(int, input().split())
    total_cost += a * b
print('Yes' if total_cost == receipt else 'No')