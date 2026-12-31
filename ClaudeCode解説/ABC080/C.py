N = int(input())
F = [int(input().replace(" ", ""), 2) for _ in range(N)]
P = [list(map(int, input().split())) for _ in range(N)]

best = -float("inf")
for mine in range(1, 1 << 10):  # 0（全部閉店）は不可
    profit = 0
    for shop, table in zip(F, P):
        both = bin(mine & shop).count("1")  # 両方が開いている時間帯の数
        profit += table[both]
    best = max(best, profit)
print(best)
