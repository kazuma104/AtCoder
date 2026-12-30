import sys
from bisect import bisect_right
import numpy as np


def suffix_array(codes):
    n = len(codes)
    rank = codes.astype(np.int64)
    length = 1
    while True:
        second = np.zeros(n, dtype=np.int64)
        if length < n:
            second[:-length] = rank[length:] + 1
        key = rank * (n + 200) + second
        order = np.argsort(key, kind="stable")
        ordered = key[order]
        rank = np.empty(n, dtype=np.int64)
        rank[order] = np.concatenate([[0], np.cumsum(ordered[1:] != ordered[:-1])])
        if rank.max() == n - 1:
            return order.tolist(), rank.tolist()
        length *= 2


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = data[1:1 + N]
    X = map(int, data[2 + N:])
    text = "!".join(S) + "!"  # 「!」はどの英小文字より小さい
    n = len(text)
    word = []  # どの文字列か
    first = []  # その文字列の始まりの場所
    rest = []  # その文字列の最後までの長さ
    for k, s in enumerate(S, 1):
        begin = len(word)
        word += [k] * (len(s) + 1)
        first += [begin] * (len(s) + 1)
        rest += range(len(s), -1, -1)
    order, rank = suffix_array(np.frombuffer(text.encode(), dtype=np.uint8))

    # 1 つ前の接尾辞と同じ先頭の長さ（文字列の終わりで止める）
    lcp = [0] * n
    h = 0
    for i in range(n):
        if rank[i] == 0:
            h = 0
            continue
        j = order[rank[i] - 1]
        limit = min(rest[i], rest[j])
        while h < limit and text[i + h] == text[j + h]:
            h += 1
        h = min(h, limit)
        lcp[rank[i]] = h
        if h > 0:
            h -= 1

    # 後ろから、（長さの下、回数、始まりの場所、個数）のまとまりを作る
    blocks = []
    stack = [(-1, n)]  # (lcp の値, 番号)
    for i in range(n - 1, -1, -1):
        high = rest[order[i]]
        low_limit = lcp[i]
        while high > low_limit:
            value, k = stack[-1]
            low = max(value, low_limit)
            if low < high:
                blocks.append((low, k - i, order[i], (high - low) * (k - i)))
                high = low
            if value >= low_limit:
                stack.pop()
        while stack[-1][0] >= low_limit:
            stack.pop()
        stack.append((low_limit, i))
    blocks.reverse()
    total = [0]
    for block in blocks:
        total.append(total[-1] + block[3])
    out = []
    for x in X:
        b = bisect_right(total, x - 1) - 1
        low, count, place, _ = blocks[b]
        length = low + 1 + (x - 1 - total[b]) // count
        L = place - first[place] + 1
        out.append(f"{word[place]} {L} {L + length - 1}")
    print("\n".join(out))


main()
