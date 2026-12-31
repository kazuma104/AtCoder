import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    differ = [0] * (N + 1)  # 親と色が違えば 1
    count = [[1, 0] for _ in range(N + 1)]  # 根と同じ色、違う色の個数
    ans = 0
    out = []
    for i in range(2, 2 + 2 * Q, 2):
        u, v = data[i], data[i + 1]
        c = 1  # つなぐ 2 つの根の色が違えば 1
        while parent[u] != u:
            c ^= differ[u]
            u = parent[u]
        while parent[v] != v:
            c ^= differ[v]
            v = parent[v]
        if u == v:
            if c == 1:  # 同じ色の 2 頂点をつないでしまった
                out += [-1] * (Q - len(out))
                break
        else:
            if sum(count[u]) < sum(count[v]):
                u, v = v, u
            a, b = count[u], count[v]
            ans -= min(a) + min(b)
            parent[v] = u
            differ[v] = c
            a[0] += b[c]
            a[1] += b[1 - c]
            ans += min(a)
        out.append(ans)
    print("\n".join(map(str, out)))


main()
