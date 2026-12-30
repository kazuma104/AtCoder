def main():
    N, X, M = map(int, input().split())

    order = []  # 出てきた値を順番に記録
    index = [-1] * M  # index[v] = 値 v が最初に出た位置
    a = X % M
    while index[a] == -1:
        index[a] = len(order)
        order.append(a)
        a = a * a % M

    # order = [ループ前の部分] + [ループ部分]
    head = index[a]  # ループが始まる位置
    loop = order[head:]

    if N <= len(order):
        print(sum(order[:N]))
        return

    rest = N - head  # ループ部分に入ってから足す項の数
    laps, extra = divmod(rest, len(loop))
    print(sum(order[:head]) + laps * sum(loop) + sum(loop[:extra]))


if __name__ == "__main__":
    main()
