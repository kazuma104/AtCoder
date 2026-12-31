import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    diff = [0] * (N + 1)  # 自分の値 - 親の値
    size = [1] * (N + 1)

    def find(v):  # 根と、（自分の値 - 根の値）を返す
        path = []
        while parent[v] != v:
            path.append(v)
            v = parent[v]
        total = 0
        for u in reversed(path):  # 根に近い方から、直接つなぎ直す
            total += diff[u]
            diff[u] = total
            parent[u] = v
        return v, total

    ans = []
    for q in range(1, Q + 1):
        a, b, d = data[3 * q - 1:3 * q + 2]
        ra, A = find(a)
        rb, B = find(b)
        if ra == rb:
            if A - B == d:
                ans.append(q)
            continue
        ans.append(q)
        x = A - B - d  # X_rb - X_ra
        if size[ra] < size[rb]:
            ra, rb, x = rb, ra, -x
        parent[rb] = ra
        diff[rb] = x
        size[ra] += size[rb]
    print(*ans)


main()
