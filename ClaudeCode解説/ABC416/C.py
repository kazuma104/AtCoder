from itertools import product

N, K, X = map(int, input().split())
S = [input() for _ in range(N)]
print(sorted("".join(p) for p in product(S, repeat=K))[X - 1])
