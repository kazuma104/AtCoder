N = int(input())
A = list(map(int, input().split()))
best = 0
for start in range(2):
    last = {}  # 値 -> 最後に出た組の始まりの場所
    left = start
    for i in range(start, N - 1, 2):
        a = A[i]
        if a != A[i + 1]:
            left = i + 2
            continue
        if a in last and last[a] >= left:
            left = last[a] + 2
        last[a] = i
        best = max(best, i + 2 - left)
print(best)
