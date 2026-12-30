from itertools import permutations

N, M = map(int, input().split())
S = [input() for _ in range(N)]


def near(a, b):
    return sum(x != y for x, y in zip(a, b)) == 1


ok = any(all(near(p[i], p[i + 1]) for i in range(N - 1)) for p in permutations(S))
print("Yes" if ok else "No")
