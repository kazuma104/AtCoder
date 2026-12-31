N = int(input())
red = [tuple(map(int, input().split())) for _ in range(N)]
blue = sorted(tuple(map(int, input().split())) for _ in range(N))

pairs = 0
for c, d in blue:  # x の小さい順
    partners = [(b, a) for a, b in red if a < c and b < d]
    if partners:
        b, a = max(partners)  # y が一番大きい赤い点
        red.remove((a, b))
        pairs += 1
print(pairs)
