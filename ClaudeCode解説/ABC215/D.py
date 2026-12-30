N, M = map(int, input().split())
A = list(map(int, input().split()))
MAX = max(max(A), M)
exists = [False] * (MAX + 1)
for a in A:
    exists[a] = True

ok = [True] * (MAX + 1)
for d in range(2, MAX + 1):
    if any(exists[d::d]):
        for k in range(d, M + 1, d):
            ok[k] = False
answer = [k for k in range(1, M + 1) if ok[k]]
print(len(answer))
print("\n".join(map(str, answer)))
