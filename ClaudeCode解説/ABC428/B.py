from collections import Counter

N, K = map(int, input().split())
S = input()
c = Counter(S[i:i + K] for i in range(N - K + 1))
m = max(c.values())
print(m)
print(*sorted(t for t in c if c[t] == m))
