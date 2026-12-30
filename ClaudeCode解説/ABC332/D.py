from itertools import combinations, permutations

H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
B = [list(map(int, input().split())) for _ in range(H)]


def inversions(p):
    return sum(x > y for x, y in combinations(p, 2))


best = 10**9
for p in permutations(range(H)):
    for q in permutations(range(W)):
        if all(A[p[i]][q[j]] == B[i][j] for i in range(H) for j in range(W)):
            best = min(best, inversions(p) + inversions(q))
print(best if best < 10**9 else -1)
