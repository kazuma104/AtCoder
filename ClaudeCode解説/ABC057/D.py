from math import comb

N, A, B = map(int, input().split())
v = sorted(map(int, input().split()), reverse=True)

print(sum(v[:A]) / A)

x = v[A - 1]
c = v.count(x)
if v[0] == x:  # 上から A 個が全部同じ
    print(sum(comb(c, i) for i in range(A, min(B, c) + 1)))
else:
    print(comb(c, v[:A].count(x)))
