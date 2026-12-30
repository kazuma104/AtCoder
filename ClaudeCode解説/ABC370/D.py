import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, Q = data[:3]
    w = W + 2
    size = (H + 2) * w
    steps = (1, -1, w, -w)
    nexts = [list(range(size)) for _ in range(4)]
    alive = [False] * size
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            alive[i * w + j] = True
    rest = H * W

    def destroy(v):
        nonlocal rest
        alive[v] = False
        rest -= 1
        for k in range(4):
            nexts[k][v] = v + steps[k]

    for q in range(3, 3 + 2 * Q, 2):
        v = data[q] * w + data[q + 1]
        if alive[v]:
            destroy(v)
            continue
        found = []
        for nxt in nexts:
            u = v
            while nxt[u] != u:
                nxt[u] = nxt[nxt[u]]
                u = nxt[u]
            if alive[u]:
                found.append(u)
        for u in found:
            destroy(u)
    print(rest)


main()
