from math import gcd

N, M = map(int, input().split())
B = [int(a) // 2 for a in input().split()]

L = 1
for b in B:
    L = L * b // gcd(L, b)
    if L > M:  # これ以上大きくなると答えは 0
        break

if L > M or any(L // b % 2 == 0 for b in B):
    print(0)
else:
    print((M // L + 1) // 2)
