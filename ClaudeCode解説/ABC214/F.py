S = input()
MOD = 10**9 + 7
# 場所を 2 つずらして、場所 -2 を番号 0 にする
prefix = [0, 1, 1]  # prefix[k] = 番号 0 〜 k-1 の f の合計
last = {}
for i, c in enumerate(S):
    p = last.get(c, -1)
    # 番号 (p-1)+2 〜 (i-2)+2 の合計
    f = (prefix[i + 1] - prefix[p + 1]) % MOD
    prefix.append((prefix[-1] + f) % MOD)
    last[c] = i
print((prefix[-1] - 1) % MOD)  # 何も選ばないものを除く
