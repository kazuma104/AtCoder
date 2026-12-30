import sys
input = sys.stdin.readline

N, W = map(int, input().split())
cheese = [tuple(map(int, input().split())) for _ in range(N)]
cheese.sort(reverse=True)
total = 0
for a, b in cheese:
    use = min(b, W)
    total += a * use
    W -= use
print(total)
