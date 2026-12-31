import sys
from array import array


def main():
    S, _, *T = sys.stdin.buffer.read().split()
    total = sum(map(len, T)) + 1
    go = array("i", [0]) * (26 * total)  # go[26 v + c] = 次の頂点
    n = 1
    end = []
    for t in T:
        v = 0
        for c in t:
            p = 26 * v + c - 97
            u = go[p]
            if u == 0:
                u = n
                go[p] = u
                n += 1
            v = u
        end.append(v)
    fail = [0] * n
    order = [go[c] for c in range(26) if go[c]]  # 根の子
    for v in order:
        f = 26 * fail[v]
        p = 26 * v
        for c in range(26):
            u = go[p + c]
            if u:
                fail[u] = go[f + c]
                order.append(u)
            else:
                go[p + c] = go[f + c]
    count = [0] * n
    v = 0
    for c in S:
        v = go[26 * v + c - 97]
        count[v] += 1
    for v in reversed(order):
        count[fail[v]] += count[v]
    print("\n".join(str(count[v]) for v in end))


main()
