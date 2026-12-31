S = input()
MOD = 2019
count = [0] * MOD
count[0] = 1  # 何もない部分
ans = 0
remainder = 0
ten = 1
for c in reversed(S):
    remainder = (remainder + int(c) * ten) % MOD
    ten = ten * 10 % MOD
    ans += count[remainder]
    count[remainder] += 1
print(ans)
