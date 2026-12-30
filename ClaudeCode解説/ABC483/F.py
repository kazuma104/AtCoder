import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    A, B = data[1:2 * N + 1:2], data[2:2 * N + 2:2]
    X = data[2 * N + 2:]
    TOP = 500001
    D = np.zeros(2 * TOP + 10, dtype=np.int64)  # はみ出す分も用意しておく
    first = B - A  # 初めて下がる場所

    amount = np.bincount(B, minlength=TOP)
    table = (np.arange(TOP) <= 1000) | (amount * 8 >= np.arange(TOP))
    table &= amount > 0
    in_table = table[B]
    order = np.argsort(B[in_table], kind="stable")
    values = B[in_table][order]
    places = first[in_table][order]
    start = 0
    for b in np.flatnonzero(table).tolist():
        end = start + int(amount[b])
        row = np.bincount(places[start:end] % b, minlength=b) * b
        rows = TOP // b + 1
        D[:rows * b].reshape(rows, b)[:] += row
        start = end

    b = B[~in_table]
    place = first[~in_table]
    while len(b):  # k 回目に下がる場所
        D[:TOP] += np.bincount(place, b, TOP).astype(np.int64)
        place = place + b
        ok = place < TOP
        b, place = b[ok], place[ok]
    D[0] = 0
    down = np.cumsum(D[:TOP])
    print("\n".join(map(str, (X * N + int(A.sum()) - down[X]).tolist())))


main()
