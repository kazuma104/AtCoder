def main():
    H, W, K = map(int, input().split())
    x1, y1, x2, y2 = map(int, input().split())
    MOD = 998244353
    # both: 行も列も同じ、row: 行だけ同じ、col: 列だけ同じ、none: どちらも違う
    both = row = col = none = 0
    if x1 == x2 and y1 == y2:
        both = 1
    elif x1 == x2:
        row = 1
    elif y1 == y2:
        col = 1
    else:
        none = 1
    for _ in range(K):
        both, row, col, none = (
            (row + col) % MOD,
            (both * (W - 1) + row * (W - 2) + none) % MOD,
            (both * (H - 1) + col * (H - 2) + none) % MOD,
            (row * (H - 1) + col * (W - 1) + none * (H - 2 + W - 2)) % MOD,
        )
    print(both)


main()
