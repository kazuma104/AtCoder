L, R = map(int, input().split())
MOD = 10**9 + 7

# 状態 = (もう 1 が出たか, x が L と同じか, y が R と同じか)
dp = {(False, True, True): 1}
for i in range(60, -1, -1):
    l = L >> i & 1
    r = R >> i & 1
    new = {}
    for (started, same_l, same_r), ways in dp.items():
        for a, b in ((0, 0), (0, 1), (1, 1)):
            if not started and a != b:  # 最初の 1 は (1, 1) だけ
                continue
            if same_l and a < l:  # x が L より小さくなる
                continue
            if same_r and b > r:  # y が R より大きくなる
                continue
            key = (started or a == 1, same_l and a == l, same_r and b == r)
            new[key] = (new.get(key, 0) + ways) % MOD
    dp = new
print(sum(ways for key, ways in dp.items() if key[0]) % MOD)
