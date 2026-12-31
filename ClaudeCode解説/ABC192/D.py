X = input()
M = int(input())
d = max(map(int, X))


def value(n):
    result = 0
    for c in X:
        result = result * n + int(c)
    return result


if len(X) == 1:
    print(1 if int(X) <= M else 0)
else:
    ok, ng = d, M + 1
    ng = max(ng, d + 1)
    while ng - ok > 1:
        mid = (ok + ng) // 2
        if value(mid) <= M:
            ok = mid
        else:
            ng = mid
    print(ok - d)
