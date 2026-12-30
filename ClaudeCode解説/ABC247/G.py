import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)[1:].reshape(-1, 3)
    SIZE = 150
    BAD = -10**15
    W = np.full((SIZE, SIZE), BAD, dtype=np.int64)  # 大学と分野ごとの一番強い人
    np.maximum.at(W, (data[:, 0] - 1, data[:, 1] - 1), data[:, 2])

    partner_a = [-1] * SIZE  # 大学の相手の分野
    partner_b = [-1] * SIZE  # 分野の相手の大学
    total = 0
    answers = []
    index = np.arange(SIZE)
    while True:
        da = np.array([0 if p < 0 else BAD for p in partner_a], dtype=np.int64)
        db = np.full(SIZE, BAD, dtype=np.int64)
        before = np.full(SIZE, -1)  # 分野 b に、どの大学から来たか
        while True:
            table = da[:, None] + W
            best_a = table.argmax(axis=0)
            value = table[best_a, index]
            better = value > db
            if not better.any():
                break
            db = np.where(better, value, db)
            before = np.where(better, best_a, before)
            for b in np.nonzero(better)[0].tolist():
                a = partner_b[b]
                if a >= 0:
                    da[a] = max(da[a], db[b] - W[a, b])
        # 使っていない分野の中で、一番良いもの
        goal = -1
        for b in range(SIZE):
            if partner_b[b] < 0 and db[b] > BAD // 10 and (goal < 0 or db[b] > db[goal]):
                goal = b
        if goal < 0:
            break
        total += int(db[goal])
        answers.append(total)
        b = goal
        while b >= 0:  # 道をもどりながら、相手を変える
            a = int(before[b])
            following = partner_a[a]
            partner_a[a] = b
            partner_b[b] = a
            b = following
    print(len(answers))
    print(*answers, sep="\n")


main()
