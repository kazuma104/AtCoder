N = int(input())
a = list(map(int, input().split()))

total = sum(a)
upper = 0
best = float("inf")
for x in a[:-1]:  # 最後の1枚は必ず残す
    upper += x
    best = min(best, abs(2 * upper - total))
print(best)
