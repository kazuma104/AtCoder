def main():
    N = int(input())

    ans = 0
    for d in range(1, N + 1):
        m = N // d  # N 以下にある d の倍数の個数
        # d + 2d + ... + md = d * (1 + 2 + ... + m)
        ans += d * m * (m + 1) // 2
    print(ans)


if __name__ == "__main__":
    main()
