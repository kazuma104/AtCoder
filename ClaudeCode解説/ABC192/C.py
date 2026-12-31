N, K = map(int, input().split())
for _ in range(K):
    small = "".join(sorted(str(N)))
    N = int(small[::-1]) - int(small)
print(N)
