N, K = input().split()
K = int(K)
MOD = 10**9 + 7

dp = [0] * 18
used = set()  # N の上の桁で使った数字
for i, c in enumerate(N):
    digit = int(c, 16)
    new = [0] * 18
    for k in range(1, 17):
        new[k] = (dp[k] * k + dp[k - 1] * (17 - k)) % MOD
    if i > 0:
        new[1] += 15  # この桁から始まる
    # N と同じだったものが、この桁で小さくなる
    for d in range(1 if i == 0 else 0, digit):
        new[len(used) + (d not in used)] += 1
    used.add(digit)
    dp = new
print((dp[K] + (len(used) == K)) % MOD)
