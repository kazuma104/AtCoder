def main():
    H, W, N = map(int, input().split())
    C = [list(map(int, input())) for _ in range(H)]
    MOD = 998244353

    def make_table(rows, columns, cell):
        # table[集合] = 次の集合のリスト（数字ごと、空は除く）
        table = []
        for s in range(1 << rows):
            nexts = [0] * 10
            for i in range(rows):
                if s >> i & 1:
                    for j in range(columns):
                        nexts[cell(i, j)] |= 1 << j
            table.append([x for x in nexts if x])
        return table

    first = make_table(H, W, lambda i, j: C[i][j])
    second = make_table(W, H, lambda i, j: C[j][i])

    dp = [0] * (1 << H)
    dp[-1] = 1
    for turn in range(2 * N):
        if turn % 2 == 0:
            table, new = first, [0] * (1 << W)
        else:
            table, new = second, [0] * (1 << H)
        for s, ways in enumerate(dp):
            if ways:
                for to in table[s]:
                    new[to] += ways
        dp = [x % MOD for x in new]
    print(sum(dp) % MOD)


main()
