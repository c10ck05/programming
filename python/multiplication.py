num1 = int(input())
num2 = input()
sum = 0
for i in range(3):
    print(num1 * int(num2[2 - i]))
    sum += num1 * int(num2[2 - i]) * 10 ** i
print(sum)