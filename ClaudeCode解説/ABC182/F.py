N, X = map(int, input().split())
A = list(map(int, input().split()))

dp = {X: 1}  # 残りの金額 → 場合の数
for unit in A[1:]:
    new = {}
    for x, ways in dp.items():
        r = x % unit
        candidates = [x] if r == 0 else [x - r, x - r + unit]
        for y in candidates:
            new[y] = new.get(y, 0) + ways
    dp = new
print(sum(dp.values()))
