import sys
from array import array


def main():
    data = sys.stdin.buffer.read().split()
    S = data[0]
    words = data[2:]
    limit = sum(map(len, words)) + 1
    go = array("i", [0]) * (26 * limit)  # 頂点 v から文字 c で移る先
    bad = bytearray(limit)  # 禁止文字列が完成しているか
    size = 1
    for w in words:
        v = 0
        for c in w:
            k = v * 26 + c - 97
            if go[k] == 0:
                go[k] = size
                size += 1
            v = go[k]
        bad[v] = 1

    fail = [0] * size
    queue = [v for v in go[:26] if v]
    for v in queue:  # 根に近い頂点から順に
        f = fail[v]
        if bad[f]:
            bad[v] = 1
        base = v * 26
        line = go[f * 26:f * 26 + 26]  # 失敗したときの移り先を写す
        for c in range(26):
            to = go[base + c]
            if to:
                fail[to] = line[c]
                line[c] = to
                queue.append(to)
        go[base:base + 26] = line

    ans = 0
    v = 0
    for c in S:
        v = go[v * 26 + c - 97]
        if bad[v]:
            ans += 1
            v = 0
    print(ans)


main()
