from collections import Counter

N, M = map(int, input().split())
A = list(map(int, input().split()))

seen = Counter({0: 1})  # 余りごとの、出てきた回数（最初は S[0] = 0）
s = 0
ans = 0
for a in A:
    s = (s + a) % M
    ans += seen[s]
    seen[s] += 1
print(ans)
