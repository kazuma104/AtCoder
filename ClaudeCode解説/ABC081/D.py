N = int(input())
a = list(map(int, input().split()))

# 絶対値が一番大きい数の位置
big = max(range(N), key=lambda i: abs(a[i]))

operations = []
for i in range(N):
    operations.append((big + 1, i + 1))  # 全部に足して符号をそろえる

if a[big] >= 0:  # 左から累積和
    for i in range(1, N):
        operations.append((i, i + 1))
else:  # 右から累積和
    for i in range(N - 1, 0, -1):
        operations.append((i + 1, i))

print(len(operations))
for x, y in operations:
    print(x, y)
