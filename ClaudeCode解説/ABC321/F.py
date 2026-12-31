import sys
import numpy as np


def main():
    input = sys.stdin.readline
    Q, K = map(int, input().split())
    MOD = 998244353
    dp = np.zeros(K + 1, dtype=np.int64)
    dp[0] = 1
    out = []
    for _ in range(Q):
        op, x = input().split()
        x = int(x)
        if x <= K:
            if op == "+":
                new = dp.copy()
                new[x:] += dp[:-x]
                dp = new % MOD
            else:
                rows = K // x + 1
                table = np.zeros(rows * x, dtype=np.int64)
                table[:K + 1] = dp
                table = table.reshape(rows, x)
                table[1::2] *= -1
                table = np.cumsum(table, axis=0)
                table[1::2] *= -1
                dp = table.ravel()[:K + 1] % MOD
        out.append(int(dp[K]))
    print("\n".join(map(str, out)))


main()
