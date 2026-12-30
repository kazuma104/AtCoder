N, D = map(int, input().split())
A = sorted(map(int, input().split()))
MOD = 998244353
up = down = 1
j = 0
same = 0
for i in range(N):
    while A[j] < A[i] - D:
        j += 1
    up = up * (i - j + 1) % MOD
    if i > 0 and A[i] == A[i - 1]:
        same += 1
    else:
        same = 1
    down = down * same % MOD  # 値ごとの (個数)! を掛けていく
print(up * pow(down, -1, MOD) % MOD)
