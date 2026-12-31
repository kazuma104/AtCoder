from math import comb

MOD = 10**9 + 7
R, C = map(int, input().split())
X, Y = map(int, input().split())
D, L = map(int, input().split())

ways = 0
for bits in range(16):
    top, bottom, left, right = [(bits >> i) & 1 for i in range(4)]
    # 空と決めた端を除いた、残りの長方形
    height = X - top - bottom
    width = Y - left - right
    if height <= 0 or width <= 0:
        continue
    count = comb(height * width, D + L)
    if (top + bottom + left + right) % 2 == 0:
        ways += count
    else:
        ways -= count

ans = (R - X + 1) * (C - Y + 1) * ways * comb(D + L, D)
print(ans % MOD)
