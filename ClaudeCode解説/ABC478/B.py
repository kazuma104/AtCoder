from itertools import combinations

N, V = map(int, input().split())
W = list(map(int, input().split()))
print(max(W[a - 1] + W[b - 1] + W[c - 1]
          for a, b, c in combinations(range(1, N + 1), 3) if a + b + c <= V))
