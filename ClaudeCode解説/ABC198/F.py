from math import comb

S = int(input())

total = comb(S - 1, 5)  # 何もしない

# 1, 1, 4：c = 1 〜 n について (S - 1 - 4c) の合計
n = max(0, (S - 2) // 4)
total += 6 * (n * (S - 1) - 2 * n * (n + 1))

# 1, 1, 2, 2：k = 1 〜 n について (k - 1)(S - 1 - 2k) の合計
n = (S - 2) // 2
sum1 = n * (n + 1) // 2  # k の合計
sum2 = n * (n + 1) * (2 * n + 1) // 6  # k^2 の合計
total += 3 * ((S + 1) * sum1 - 2 * sum2 - (S - 1) * n)

if S % 3 == 0:  # 3, 3
    total += 8 * (S // 3 - 1)
if S % 2 == 0:  # 2, 2, 2
    total += 6 * comb(S // 2 - 1, 2)

print(total // 24 % 998244353)
