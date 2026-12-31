N, M = map(int, input().split())
C = list(map(int, input().split()))
zoo = [0] * N  # 動物園ごとの、動物の集合
for m in range(M):
    K, *A = map(int, input().split())
    for a in A:
        zoo[a - 1] |= 1 << m
full = (1 << M) - 1


def dfs(i, one, two, cost):
    if two == full:
        return cost
    if i == N:
        return 10**18
    z = zoo[i]
    return min(
        dfs(i + 1, one, two, cost),
        dfs(i + 1, one | z, two | one & z, cost + C[i]),
        dfs(i + 1, one | z, two | z, cost + 2 * C[i]),
    )


print(dfs(0, 0, 0, 0))
