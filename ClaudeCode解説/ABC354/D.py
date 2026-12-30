A, B, C, D = map(int, input().split())
pattern = [[2, 1, 0, 1], [1, 2, 1, 0]]
rows = [(D + 1) // 2 - (B + 1) // 2, D // 2 - B // 2]  # y が偶数、奇数の行の数
ans = 0
for kind in range(2):
    q, r = divmod(C - A, 4)
    total = 4 * q
    for x in range(A, A + r):
        total += pattern[kind][x % 4]
    ans += total * rows[kind]
print(ans)
