import sys

data = list(map(int, sys.stdin.read().split()))
MOD = 10**9 + 7

place = {}  # place[数] = 決まっている場所
for cell, x in enumerate(data):
    if x > 0:
        place[x] = cell
free = [cell for cell in range(25) if data[cell] == 0]

# 各マスについて、同時に調べる「両隣」の組
pairs = []
for cell in range(25):
    i, j = divmod(cell, 5)
    horizontal = vertical = (0, 0)
    if 1 <= j <= 3:
        horizontal = (1 << (cell - 1), 1 << (cell + 1))
    if 1 <= i <= 3:
        vertical = (1 << (cell - 5), 1 << (cell + 5))
    pairs.append(horizontal + vertical)

dp = {0: 1}  # dp[埋まっているマスの集合] = 置き方の数
for number in range(1, 26):
    cells = [place[number]] if number in place else free
    cells = [(1 << cell,) + pairs[cell] for cell in cells]
    new = {}
    for used, ways in dp.items():
        for bit, left, right, up, down in cells:
            if used & bit:
                continue
            # 片方だけ埋まっているなら置けない
            if (not used & left) != (not used & right):
                continue
            if (not used & up) != (not used & down):
                continue
            key = used | bit
            new[key] = (new.get(key, 0) + ways) % MOD
    dp = new

print(sum(dp.values()) % MOD)
