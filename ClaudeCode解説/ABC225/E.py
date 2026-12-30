import sys
input = sys.stdin.readline

BIG = 1 << 200


def angle(x, y):
    return (y << 64) // x if x > 0 else BIG


N = int(input())
ranges = []
for _ in range(N):
    x, y = map(int, input().split())
    ranges.append((angle(x - 1, y), angle(x, y - 1)))  # (終わり, 始まり)
ranges.sort()

count = 0
last = 0
for end, start in ranges:
    if start >= last:
        count += 1
        last = end
print(count)
