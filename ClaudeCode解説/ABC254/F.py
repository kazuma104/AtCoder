import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
A = data[2:2 + N]
B = data[2 + N:2 + 2 * N]
queries = data[2 + 2 * N:].reshape(Q, 4) - 1


def range_gcd(X, l, r):  # 差の l 〜 r-1 番目の最大公約数（全部の質問をまとめて）
    now = np.abs(np.diff(X, append=X[-1]))  # 長さ 1 の区間
    result = np.zeros(Q, dtype=np.int64)
    length = r - l
    size = 1
    while size <= N:
        # 長さが size 以上 2*size 未満の質問に答える
        target = np.nonzero((length >= size) & (length < 2 * size))[0]
        result[target] = np.gcd(now[l[target]], now[r[target] - size])
        if 2 * size > N:
            break
        now = np.gcd(now[:-size], now[size:])
        size *= 2
    return result


h1, h2, w1, w2 = queries.T
ans = A[h1] + B[w1]
ans = np.gcd(ans, range_gcd(A, h1, h2))
ans = np.gcd(ans, range_gcd(B, w1, w2))
print("\n".join(map(str, ans.tolist())))
