import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    keys = []
    for i in range(N):
        x, y = data[2 + 2 * i], -data[3 + 2 * i]  # 上下を逆にして、時計回りにする
        turn = 0
        while not (x > 0 and y >= 0):
            x, y = y, -x  # 90 度回す
            turn += 1
        keys.append((turn << 100) + (y << 62) // x)
    order = sorted(set(keys))
    index = {k: i for i, k in enumerate(order)}
    place = [index[k] for k in keys]
    total = [0] * (len(order) + 1)
    for p in place:
        total[p + 1] += 1
    for i in range(len(order)):
        total[i + 1] += total[i]
    out = []
    for q in range(2 + 2 * N, 2 + 2 * N + 2 * Q, 2):
        a, b = place[data[q] - 1], place[data[q + 1] - 1]
        c = total[b + 1] - total[a]
        if a > b:
            c += N
        out.append(c)
    print("\n".join(map(str, out)))


main()
