from math import gcd

for _ in range(int(input())):
    N, D, K = map(int, input().split())
    k = K - 1
    lap = N // gcd(N, D)
    print((k * D + k // lap) % N)
