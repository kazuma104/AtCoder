import sys
import numpy as np
from itertools import groupby

MOD = 998244353


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    edges = sorted(zip(data[5::3], data[3::3], data[4::3]))
    parent = list(range(N + 1))
    dp = [[1, 1] for _ in range(N + 1)]
    children = [1] * (N + 1)  # 今の重みで合わさった子の数

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def multiply(f, g):
        if len(f) < len(g):
            f, g = g, f
        if len(f) <= 40:  # どちらも短いときは、そのまま計算
            h = [0] * (len(f) + len(g) - 1)
            for j, y in enumerate(g):
                for i, x in enumerate(f):
                    h[i + j] += int(x) * int(y)
            return [x % MOD for x in h[:K + 1]]
        f = np.asarray(f, dtype=np.int64)
        if len(g) <= 16:  # 片方が短いときは、ずらして足す
            h = np.zeros(len(f) + len(g) - 1, dtype=np.int64)
            for j, y in enumerate(g):
                h[j:j + len(f)] += f * int(y) % MOD
            return h[:K + 1] % MOD
        g = np.asarray(g, dtype=np.int64)
        # 桁あふれしないように、15 ビットずつに分ける
        f1, f0, g1, g0 = f >> 15, f & 32767, g >> 15, g & 32767
        high = np.convolve(f1, g1) % MOD
        middle = (np.convolve(f1, g0) + np.convolve(f0, g1)) % MOD
        low = np.convolve(f0, g0)
        h = (high * pow(2, 30, MOD) + middle * 32768 + low) % MOD
        return h[:K + 1]

    for _, group in groupby(edges, key=lambda e: e[0]):
        roots = []
        for _, a, b in group:
            a, b = find(a), find(b)
            if a != b:
                if len(dp[a]) < len(dp[b]):
                    a, b = b, a
                parent[b] = a
                dp[a] = multiply(dp[a], dp[b])
                dp[b] = None
                children[a] += children[b]
                roots.append(a)
        for a in roots:
            if parent[a] == a and children[a] > 1:
                if children[a] <= K:
                    dp[a][children[a]] -= 1  # 全部赤いものは
                dp[a][1] += 1  # 1 回で塗れる
                children[a] = 1

    result = [1]
    for v in range(1, N + 1):
        if parent[v] == v:
            result = multiply(result, dp[v])
    print(int(sum(result[:K + 1])) % MOD)


main()
