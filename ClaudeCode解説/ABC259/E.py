import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    pos = 1
    best = {}  # 素数 → (最大の指数, 持っている数の番号。2 つ以上なら -1)
    for i in range(N):
        m = data[pos]
        pos += 1
        for _ in range(m):
            p, e = data[pos], data[pos + 1]
            pos += 2
            if p not in best or best[p][0] < e:
                best[p] = (e, i)
            elif best[p][0] == e:
                best[p] = (e, -1)
    changed = {i for e, i in best.values() if i >= 0}
    print(len(changed) + (1 if len(changed) < N else 0))


main()
