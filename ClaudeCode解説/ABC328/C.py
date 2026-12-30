import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
S = input().strip()
total = [0] * (N + 1)
for p in range(1, N):
    total[p] = total[p - 1] + (S[p - 1] == S[p])
out = []
for _ in range(Q):
    l, r = map(int, input().split())
    out.append(total[r - 1] - total[l - 1])
print("\n".join(map(str, out)))
