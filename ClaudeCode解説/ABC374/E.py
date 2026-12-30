N, X = map(int, input().split())
process = [tuple(map(int, input().split())) for _ in range(N)]


def cost(W):
    total = 0
    for a, p, b, q in process:
        best = 1 << 60
        for i in range(b + 1):  # S を i 台
            rest = max(0, W - i * a)
            best = min(best, i * p + (rest + b - 1) // b * q)
            if rest == 0:
                break
        for i in range(a + 1):  # T を i 台
            rest = max(0, W - i * b)
            best = min(best, i * q + (rest + a - 1) // a * p)
            if rest == 0:
                break
        total += best
        if total > X:
            break
    return total


ok, ng = 0, 200 * X + 1
while ng - ok > 1:
    W = (ok + ng) // 2
    if cost(W) <= X:
        ok = W
    else:
        ng = W
print(ok)
