import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    root = list(range(N + 1))
    box = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    out = []
    pos = 2
    for _ in range(Q):
        t, x = data[pos], data[pos + 1]
        pos += 2
        if t == 1:
            y = data[pos]
            pos += 1
            if root[y] < 0:
                continue
            if root[x] < 0:
                root[x] = root[y]
                box[root[x]] = x
            else:
                parent[root[y]] = root[x]
            root[y] = -1
        elif t == 2:
            ball = len(parent)
            parent.append(ball)
            box.append(x)
            if root[x] < 0:
                root[x] = ball
            else:
                parent[ball] = root[x]
        else:
            out.append(box[find(x)])
    print("\n".join(map(str, out)))


main()
