from math import isqrt


def main():
    N, M = map(int, input().split())
    ans = 10**18
    for a in range(1, min(N, isqrt(M) + 1) + 1):
        b = (M + a - 1) // a
        if b <= N and a * b < ans:
            ans = a * b
    print(ans if ans < 10**18 else -1)


main()
