N, M = map(int, input().split())
A = []
out = []


def dfs(low):  # 次の数は low 以上
    i = len(A) + 1
    if i > N:
        out.append(" ".join(map(str, A)))
        return
    for x in range(low, M - 10 * (N - i) + 1):
        A.append(x)
        dfs(x + 10)
        A.pop()


dfs(1)
print(len(out))
print("\n".join(out))
