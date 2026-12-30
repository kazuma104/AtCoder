import numpy as np

line = input().split()
N = line[0]
M = int(line[1]) if len(line) > 1 else int(input())
C = list(map(int, input().split()))
MOD = 998244353
FULL = 1 << M
bit = [0] * 10  # 数字ごとのビット（必要でなければ 0）
for i, c in enumerate(C):
    bit[c] = 1 << i

# source[d] = 数字 d を付けて集合 s になる、前の集合（なければ番号 FULL）
sets = np.arange(FULL)
same = np.full((10, FULL), FULL)  # もう d を使っていた場合
less = np.full((10, FULL), FULL)  # 初めて d を使う場合
for d in range(10):
    if bit[d] == 0:
        same[d] = sets
    else:
        has = (sets & bit[d]) > 0
        same[d][has] = sets[has]
        less[d][has] = sets[has] ^ bit[d]
source = np.concatenate([same, less])
digit = np.concatenate([np.arange(10), np.arange(10)])

count = np.zeros(FULL + 1, dtype=np.int64)  # 最後の 1 個は、いつも 0
total = np.zeros(FULL + 1, dtype=np.int64)
tight_set = 0  # N と同じ数の、集合と値
tight_value = 0
for i, c in enumerate(map(int, N)):
    from_count = count[source]
    new_count = from_count.sum(axis=0) % MOD
    new_total = (total[source].sum(axis=0) % MOD * 10 + digit @ from_count) % MOD
    for d in range(10):
        if i > 0 and d > 0:  # ここから始まる
            new_count[bit[d]] += 1
            new_total[bit[d]] += d
        if d < c and (i > 0 or d > 0):  # N と同じものから、小さくなる
            s = tight_set | bit[d]
            new_count[s] += 1
            new_total[s] += (tight_value * 10 + d) % MOD
    count[:FULL] = new_count
    total[:FULL] = new_total
    tight_set |= bit[c]
    tight_value = (tight_value * 10 + c) % MOD

ans = int(total[FULL - 1])
if tight_set == FULL - 1:
    ans += tight_value
print(ans % MOD)
