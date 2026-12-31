import numpy as np

MOD = 998244353


def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    if W > H:
        S = ["".join(row) for row in zip(*S)]
        H, W = W, H
    # part[n]: 隣同士が違う、長さ n の並び（3 進数、最初の文字が一番下の桁）
    part = [np.zeros(1, dtype=np.int64)]
    if W >= 1:
        part.append(np.arange(3, dtype=np.int64))
    for n in range(2, W + 1):
        old = part[-1]
        last = old // 3 ** (n - 2)
        part.append(np.concatenate([old[last != k] + k * 3 ** (n - 1) for k in range(3)]))
    # codes[c]: 左の c マスが新しい行、残りが上の行
    codes = []
    for c in range(W + 1):
        code = (part[c][:, None] + part[W - c][None, :] * 3**c).ravel()
        codes.append(np.sort(code))
    moves = []  # moves[c][k] = (元の番号, 先の番号) の一覧
    for c in range(W):
        code = codes[c]
        above = code // 3**c % 3
        left = code // 3 ** (c - 1) % 3 if c > 0 else np.full(len(code), -1)
        table = []
        for k in range(3):
            pairs = []
            for o in range(3):
                if o != k:
                    source = np.flatnonzero((above == o) & (left != k))
                    target = np.searchsorted(codes[c + 1], code[source] + (k - o) * 3**c)
                    pairs.append((source, target))
            table.append(pairs)
        moves.append(table)
    # 1 行目
    code = codes[0]
    dp = np.ones(len(code), dtype=np.int64)
    for j, s in enumerate(S[0]):
        if s != "?":
            dp[code // 3**j % 3 != int(s) - 1] = 0
    for i in range(1, H):
        for j in range(W):
            new = np.zeros(len(codes[j + 1]), dtype=np.int64)
            for k in range(3):
                if S[i][j] in ("?", str(k + 1)):
                    for source, target in moves[j][k]:
                        new[target] += dp[source]
            dp = new % MOD
    print(int(dp.sum()) % MOD)


main()
