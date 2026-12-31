import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N, M, K = int(data[0]), int(data[1]), int(data[2])
    T = np.frombuffer(data[3], dtype=np.uint8)
    S = np.frombuffer(b"".join(data[4:4 + N]), dtype=np.uint8).reshape(N, K)
    Q = int(data[4 + N])
    query = np.array(data[5 + N:], dtype=np.int64).reshape(Q, 2) - 1
    correct = np.empty((N + Q, K), dtype=np.uint8)  # 版ごとの正誤
    correct[:N] = S == T
    now = list(range(N))  # 人ごとの、今の版
    old = np.empty(Q, dtype=np.int64)  # 質問 q で古くなった版
    for q, (i, j) in enumerate(query.tolist()):
        v = now[i]
        old[q] = v
        correct[N + q] = correct[v]
        correct[N + q, j] ^= 1
        now[i] = N + q
    correct = correct.T.copy()

    zero = np.zeros(Q, dtype=np.int64)
    # （版の列、質問ごとの区間 l, r）を、作られた順と古くなった順で
    lists = [[np.arange(N + Q), zero, np.arange(N + 1, N + Q + 1)], [old, zero, np.arange(1, Q + 1)]]
    passed = np.zeros(Q, dtype=np.int64)
    alive = np.ones(Q, dtype=bool)  # 質問の人が未確定か
    result = np.zeros(Q, dtype=bool)
    for k in range(K):
        row = correct[k]
        ranks = []
        for v, l, r in lists:
            b = row[v]
            c = np.zeros(len(v) + 1, dtype=np.int64)
            np.cumsum(b, out=c[1:])
            ranks.append((b, c, c[l], c[r]))
        good = (ranks[0][3] - ranks[0][2]) - (ranks[1][3] - ranks[1][2])
        enter = passed + good <= M  # 正解者を通過にする
        passed += np.where(enter, good, 0)
        mine = row[N:].astype(bool)
        result |= alive & enter & mine
        alive &= mine != enter
        for z, (b, c, x, y) in zip(lists, ranks):
            v, l, r = z
            zeros = len(v) - c[-1]
            z[0] = np.concatenate((v[b == 0], v[b == 1]))
            z[1] = np.where(enter, l - x, zeros + x)
            z[2] = np.where(enter, r - y, zeros + y)
    print("\n".join(["Yes" if x else "No" for x in result.tolist()]))


main()
