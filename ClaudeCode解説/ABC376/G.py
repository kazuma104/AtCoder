import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        up = [0] + data[p + 1:p + 1 + N]
        total = [0] + data[p + 1 + N:p + 1 + 2 * N]
        p += 1 + 2 * N
        count = [0] + [1] * N
        group = list(range(N + 1))
        S = sum(total)
        ans = S  # どの頂点も、自分のかたまりの 1 番目
        heap = [(-float(total[v]), v << 18 | 1) for v in range(1, N + 1)]  # (−平均, 番号と個数)
        heapify(heap)
        while heap:
            _, x = heappop(heap)
            c, size = x >> 18, x & 262143
            if group[c] != c or count[c] != size:
                continue  # 古い情報
            q = up[c]  # 親のかたまりの代表
            while group[q] != q:
                group[q] = group[group[q]]
                q = group[q]
            ans += count[q] * total[c]
            group[c] = q
            count[q] += count[c]
            total[q] += total[c]
            if q:
                heappush(heap, (-total[q] / count[q], q << 18 | count[q]))
        out.append(ans % MOD * pow(S, -1, MOD) % MOD)
    print("\n".join(map(str, out)))


main()
