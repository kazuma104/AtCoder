from math import gcd

A, B = map(int, input().split())
g = gcd(A, B)
count = 1  # 1 の分
p = 2
while p * p <= g:
    if g % p == 0:
        count += 1
        while g % p == 0:
            g //= p
    p += 1
if g > 1:  # 大きな素数が残った
    count += 1
print(count)
