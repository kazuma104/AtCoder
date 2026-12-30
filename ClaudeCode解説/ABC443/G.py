import sys


def floor_sum(n, m, a, b):  # Σ_{k=0}^{n-1} floor((a k + b) / m)（a, b は 0 以上）
    ans = 0
    while True:
        ans += n * (n - 1) // 2 * (a // m) + n * (b // m)
        a %= m
        b %= m
        top = a * n + b
        if top < m:
            return ans
        n, b = top // m, top % m
        a, m = m, a


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, 1 + 4 * data[0], 4):
        N, M, A, B = data[i], data[i + 1], data[i + 2], data[i + 3]
        ans = N - floor_sum(N, M, A, B)
        a, b = A - 1, B - 1
        if a < 0:
            a += M
            ans -= N * (N - 1) // 2
        if b < 0:
            b += M
            ans -= N
        out.append(ans + floor_sum(N, M, a, b))
    print("\n".join(map(str, out)))


main()
