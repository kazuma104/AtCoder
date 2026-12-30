import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = np.array(data[1:1 + N * N]).reshape(N, N)
    p = 1 + N * N
    R = [data[p + i * (N - 1):p + (i + 1) * (N - 1)] for i in range(N)]
    p += N * (N - 1)
    D = [data[p + i * N:p + (i + 1) * N] for i in range(N - 1)]
    values, number = np.unique(P, return_inverse=True)  # 小さい順
    number = number.reshape(N, N)
    INF = 1 << 60
    # state = (count, money)。count[k], money[k] は、
    # 今までの P の最大が values[k] のときの、最小の回数と、そのときの所持金の最大
    above = [None] * N  # 1 つ上の行の、同じ列の状態

    def pay(state, cost):  # cost を払って、1 マス進む
        count, money = state
        lack = np.maximum(0, cost - money)
        times = -(-lack // values)  # 足りない分をかせぐ回数
        return count + times + 1, money + times * values - cost

    def better(s, t):  # 回数が少ない方。同じなら所持金が多い方
        use = (s[0] < t[0]) | ((s[0] == t[0]) & (s[1] > t[1]))
        return np.where(use, s[0], t[0]), np.where(use, s[1], t[1])

    def arrive(state, k):  # P の番号が k のマスに着いた
        count, money = state
        c = count[:k + 1].min()
        x = money[:k + 1][count[:k + 1] == c].max()
        count[:k], money[:k] = INF, 0
        count[k], money[k] = c, x
        return count, money

    for i in range(N):
        left = None
        for j in range(N):
            state = np.full(len(values), INF), np.zeros(len(values), dtype=np.int64)
            if i == j == 0:
                state[0][0] = 0
            if j > 0:
                state = better(state, pay(left, R[i][j - 1]))
            if i > 0:
                state = better(state, pay(above[j], D[i - 1][j]))
            state = arrive(state, number[i, j])
            above[j] = left = state
    print(state[0].min())


main()
