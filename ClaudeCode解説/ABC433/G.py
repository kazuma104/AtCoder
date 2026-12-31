import sys


def main():
    data = sys.stdin.buffer.read().split()
    out = []
    for S in data[1:]:
        n = len(S)
        go = [0] * (26 * 2 * n)  # 矢印（0 は「なし」。最初の状態 0 に入る矢印はない）
        length = [0] * (2 * n)
        link = [-1] * (2 * n)
        size = 1
        last = 0
        for c in S:
            c -= 97
            v = size
            size += 1
            length[v] = length[last] + 1
            p = last
            while p >= 0 and go[26 * p + c] == 0:
                go[26 * p + c] = v
                p = link[p]
            if p < 0:
                link[v] = 0
            else:
                q = go[26 * p + c]
                if length[p] + 1 == length[q]:
                    link[v] = q
                else:  # q を2つに分ける
                    w = size
                    size += 1
                    length[w] = length[p] + 1
                    for k in range(26):
                        go[26 * w + k] = go[26 * q + k]
                    link[w] = link[q]
                    link[q] = link[v] = w
                    while p >= 0 and go[26 * p + c] == q:
                        go[26 * p + c] = w
                        p = link[p]
            last = v
        # 長い順に、勝ち負けを決める（長さごとに集める）
        head = [-1] * (n + 1)
        following = [-1] * size
        for v in range(size):
            following[v] = head[length[v]]
            head[length[v]] = v
        win = [False] * size
        for d in range(n, -1, -1):
            v = head[d]
            while v >= 0:
                for k in range(26 * v, 26 * v + 26):
                    u = go[k]
                    if u and not win[u]:
                        win[v] = True
                        break
                v = following[v]
        out.append("Alice" if win[0] else "Bob")
    print("\n".join(out))


main()
