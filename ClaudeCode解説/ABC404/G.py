import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    conditions = [(data[i] - 1, data[i + 1], data[i + 2]) for i in range(2, 2 + 3 * M, 3)]
    P = list(range(N + 1))
    for _ in range(N + 2):
        changed = False
        for l, r, s in conditions:
            a, b = P[l], P[r]
            if b < a + s:
                P[r] = a + s
                changed = True
            elif a < b - s:
                P[l] = b - s
                changed = True
        for i in range(1, N + 1):
            if P[i] <= P[i - 1]:
                P[i] = P[i - 1] + 1
                changed = True
        if P[0] > 0:  # 0 にもどる、プラスの輪がある
            break
        if not changed:
            print(P[N])
            return
    print(-1)


main()
