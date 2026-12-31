from collections import defaultdict

N, K = map(int, input().split())
A = list(map(int, input().split()))

keys = [0]  # (S_i − i) を K で割った余り
total = 0
for i, a in enumerate(A, start=1):
    total += a
    keys.append((total - i) % K)

count = defaultdict(int)
ans = 0
for r in range(N + 1):
    if r >= K:  # 個数が K 以上になる l を外す
        count[keys[r - K]] -= 1
    ans += count[keys[r]]
    count[keys[r]] += 1
print(ans)
