import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] * (N + 1)
    alive = []  # 0 でない要素
    ans = 0
    out = []
    p = 2
    for _ in range(Q):
        if data[p] == 1:
            x = data[p + 1]
            p += 2
            a = A[x]
            if a == 0:
                alive.append(x)
            A[x] = a + 1
            ans ^= a ^ (a + 1)
        else:
            p += 1
            rest = []
            for x in alive:
                a = A[x]
                A[x] = a - 1
                ans ^= a ^ (a - 1)
                if a > 1:
                    rest.append(x)
            alive = rest
        out.append(ans)
    print("\n".join(map(str, out)))


main()
