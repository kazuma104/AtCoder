import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    queries = [data[2 + 5 * i:7 + 5 * i] for i in range(Q)]

    # 0 にしてはいけないマス（いもす法）
    cover = np.zeros((N + 2, N + 2), dtype=np.int64)
    number = {}  # 角 (i, j) → 変数の番号（0 番のビットは右辺）
    rows = {}  # 一番上のビット → 式
    ok = True
    for a, b, c, d, e in queries:
        if e == 0:
            continue
        cover[a, c] += 1
        cover[a, d + 1] -= 1
        cover[b + 1, c] -= 1
        cover[b + 1, d + 1] += 1
        row = e - 1
        for corner in ((b, d), (a - 1, d), (b, c - 1), (a - 1, c - 1)):
            if corner not in number:
                number[corner] = len(number) + 1
            row ^= 1 << number[corner]
        while row > 1:  # 掃き出し法
            top = row.bit_length() - 1
            if top not in rows:
                rows[top] = row
                break
            row ^= rows[top]
        if row == 1:  # 0 = 1 になった
            ok = False
    must = np.cumsum(np.cumsum(cover, axis=0), axis=1)[1:N + 1, 1:N + 1] > 0
    zeros = np.zeros((N + 1, N + 1), dtype=np.int64)
    zeros[1:, 1:] = np.cumsum(np.cumsum(~must, axis=0), axis=1)
    for a, b, c, d, e in queries:
        if e == 0 and zeros[b, d] - zeros[a - 1, d] - zeros[b, c - 1] + zeros[a - 1, c - 1] == 0:
            ok = False
    if not ok:
        print("No")
        return

    # 下のビットの変数から順に値を決める
    solution = 1  # 右辺のビットを 1 にしておく
    for top in sorted(rows):
        if bin(rows[top] & solution).count("1") % 2:
            solution |= 1 << top
    X = np.zeros((N + 1, N + 1), dtype=np.int64)
    for (i, j), k in number.items():
        X[i, j] = solution >> k & 1
    cell = X[1:, 1:] ^ X[:-1, 1:] ^ X[1:, :-1] ^ X[:-1, :-1]
    answer = np.where(must, cell + 1, 0)
    print("Yes")
    print("\n".join(" ".join(map(str, row)) for row in answer.tolist()))


main()
