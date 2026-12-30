N, M, K = map(int, input().split())
tests = []
for _ in range(M):
    _, *keys, result = input().split()
    mask = sum(1 << int(a) - 1 for a in keys)
    tests.append((mask, result == "o"))
ans = 0
for S in range(1 << N):
    if all((bin(S & mask).count("1") >= K) == opened for mask, opened in tests):
        ans += 1
print(ans)
