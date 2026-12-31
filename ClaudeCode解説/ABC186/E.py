from math import gcd

T = int(input())
for _ in range(T):
    N, S, K = map(int, input().split())
    g = gcd(N, K)
    if S % g != 0:
        print(-1)
    else:
        n = N // g
        print(-(S // g) * pow(K // g, -1, n) % n)
