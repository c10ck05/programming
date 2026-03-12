# 별 1
for i in range(1,int(input())+1):
    print('*'*i)

# 별 2
n = int(input())
for i in range(1, n + 1):
    # i개의 별('*' * i)을 n칸 너비 안에서 오른쪽 정렬(>)
    print(f"{'*' * i:>{n}}")