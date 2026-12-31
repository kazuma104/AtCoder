def main():
    N, D = map(int, input().split())
    W = list(map(int, input().split()))
    full = 1 << N
    square = [0] * full  # 重さの合計の 2 乗
    for S in range(1, full):
        s = 0
        for i in range(N):
            if S >> i & 1:
                s += W[i]
        square[S] = s * s
    dp = square[:]
    for _ in range(D - 1):
        new = dp[:]  # 空の袋
        for S in range(1, full):
            top = 1 << (S.bit_length() - 1)
            rest = S ^ top
            best = dp[S]
            U = rest  # 最後の袋に入れないもの
            while U:
                x = dp[U] + square[S ^ U]
                if x < best:
                    best = x
                U = (U - 1) & rest
            new[S] = best
        dp = new
    total = sum(W)
    # Σx²/D - (Σx/D)² = (D Σx² - (Σx)²) / D²
    print((D * dp[full - 1] - total * total) / (D * D))


main()
