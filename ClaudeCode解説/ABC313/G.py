def floor_sum(n, m, a, b):  # Σ_{i=0}^{n-1} (a * i + b) // m
    ans = 0
    while True:
        ans += (n - 1) * n // 2 * (a // m) + n * (b // m)
        a %= m
        b %= m
        top = a * n + b
        if top < m:
            return ans
        n, b = divmod(top, m)
        m, a = a, m


def main():
    N = int(input())
    A = sorted(map(int, input().split()))
    ans = 0
    small = 0  # k 以下の a の合計
    for i in range(N - 1):
        small += A[i]
        length = A[i + 1] - A[i]
        if length:
            slope = N - 1 - i
            # k = A[i] 〜 A[i+1] - 1 について S(k) = small + slope * k
            ans += floor_sum(length, N, slope, small + slope * A[i]) + length
    ans += sum(A) // N + 1  # k = 最大の a
    print(ans % 998244353)


main()
