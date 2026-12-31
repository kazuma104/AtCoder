from math import lcm

N, M, K = map(int, input().split())
L = lcm(N, M)
low, high = 0, 10**19  # low では足りない、high では足りる
while high - low > 1:
    x = (low + high) // 2
    if x // N + x // M - 2 * (x // L) >= K:
        high = x
    else:
        low = x
print(high)
