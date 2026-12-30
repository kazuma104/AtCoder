N = int(input())
S = input()

left_w = 0  # 左にいる W の数
right_e = S.count("E")  # 右にいる E の数
best = N
for c in S:
    if c == "E":
        right_e -= 1  # この人自身は右から外す
    best = min(best, left_w + right_e)
    if c == "W":
        left_w += 1
print(best)
