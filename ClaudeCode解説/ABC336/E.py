import numpy as np

digits = list(map(int, input()))
answer = 0
for s in range(1, 9 * len(digits) + 1):
    # dp[合計][余り] = もう N より小さいと決まっているものの個数
    dp = np.zeros((s + 1, s), dtype=np.int64)
    total = value = 0  # N と同じ道をたどっているもの
    r = np.arange(s)
    for d in digits:
        # 余りを 10 倍する（行き先が同じものは足し合わせる）
        move = np.zeros((s + 1, s), dtype=np.int64)
        target = r * 10 % s
        period = s // np.gcd(10, s)
        for start in range(0, s, period):  # この範囲の中では、行き先が全部違う
            move[:, target[start:start + period]] += dp[:, start:start + period]
        new = np.zeros((s + 1, s), dtype=np.int64)
        for c in range(min(9, s) + 1):
            new[c:, :] += np.roll(move[:s + 1 - c], c % s, axis=1)
        for c in range(d):  # ここで N より小さくなる
            if total + c <= s:
                new[total + c, (value * 10 + c) % s] += 1
        total += d
        value = value * 10 + d
        dp = new
    answer += int(dp[s, 0])
    if total == s and value % s == 0:
        answer += 1
print(answer)
