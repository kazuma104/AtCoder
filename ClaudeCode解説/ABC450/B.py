from itertools import combinations

N = int(input())
C = [list(map(int, input().split())) for _ in range(N - 1)]


def cost(i, j):
    return C[i][j - i - 1]


ok = any(cost(a, b) + cost(b, c) < cost(a, c) for a, b, c in combinations(range(N), 3))
print("Yes" if ok else "No")
