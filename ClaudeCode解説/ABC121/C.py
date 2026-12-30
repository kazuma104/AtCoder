import sys
input = sys.stdin.readline

N, M = map(int, input().split())
shops = sorted(tuple(map(int, input().split())) for _ in range(N))

total = 0
for a, b in shops:
    buy = min(b, M)  # 残りの必要な本数まで
    total += a * buy
    M -= buy
print(total)
