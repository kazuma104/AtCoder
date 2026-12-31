H, W = map(int, input().split())
MOD = 10**9 + 7
# 1つ上の行の「縦の合計」と「斜めの合計」（自分のマスの分も含む）
up = [0] * (W + 1)
diagonal = [0] * (W + 1)
ways = 0
for i in range(H):
    row = input()
    left = 0
    before = 0  # 書き換える前の、左上の値
    for j in range(W):
        saved = diagonal[j]
        if row[j] == "#":
            ways = left = 0
            up[j] = diagonal[j] = 0
        else:
            ways = (left + up[j] + before) % MOD
            if i == 0 and j == 0:
                ways = 1
            left = (left + ways) % MOD
            up[j] = (up[j] + ways) % MOD
            diagonal[j] = (before + ways) % MOD
        before = saved
print(ways)
