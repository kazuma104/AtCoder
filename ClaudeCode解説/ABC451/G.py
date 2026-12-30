import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M, K = data[p], data[p + 1], data[p + 2]
        p += 3
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 3 * M, 3):
            u, v, w = data[i], data[i + 1], data[i + 2]
            graph[u].append((v, w))
            graph[v].append((u, w))
        d = [-1] * (N + 1)
        d[1] = 0
        order = [1]
        for v in order:
            for u, w in graph[v]:
                if d[u] < 0:
                    d[u] = d[v] ^ w
                    order.append(u)
        base = []
        for i in range(p, p + 3 * M, 3):
            x = d[data[i]] ^ d[data[i + 1]] ^ data[i + 2]
            for b in base:
                if x ^ b < x:
                    x ^= b
            if x:
                base.append(x)
        p += 3 * M
        base.sort(reverse=True)
        count = {}
        for v in range(1, N + 1):
            x = d[v]
            for b in base:
                if x ^ b < x:
                    x ^= b
            count[x] = count.get(x, 0) + 1
        ans = 0  # 順番を区別した組の個数
        for x, c in count.items():
            ans += c * count.get(x ^ K, 0)
        while K:
            if K & 1:  # このビットで初めて小さくなる組
                for x, c in count.items():
                    ans += c * count.get(x ^ K ^ 1, 0)
            K >>= 1
            if K:
                half = {}
                for x, c in count.items():
                    half[x >> 1] = half.get(x >> 1, 0) + c
                count = half
        out.append((ans - N) // 2)  # 自分自身との組（XOR は 0）を除く
    print("\n".join(map(str, out)))


main()
