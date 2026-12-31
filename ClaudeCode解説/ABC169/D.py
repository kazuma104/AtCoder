N = int(input())


def times(c):
    # 1 + 2 + ... + k <= c となる最大の k
    k = 0
    while c > k:
        k += 1
        c -= k
    return k


ans = 0
p = 2
while p * p <= N:
    c = 0
    while N % p == 0:
        N //= p
        c += 1
    ans += times(c)
    p += 1
if N > 1:  # 残った大きな素数
    ans += 1
print(ans)
