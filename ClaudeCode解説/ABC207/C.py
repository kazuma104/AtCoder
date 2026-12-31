N = int(input())
segments = []
for _ in range(N):
    t, l, r = map(int, input().split())
    l, r = 2 * l, 2 * r
    if t in (2, 4):  # 右端を含まない
        r -= 1
    if t in (3, 4):  # 左端を含まない
        l += 1
    segments.append((l, r))

count = 0
for i in range(N):
    l, r = segments[i]
    for a, b in segments[:i]:
        if l <= b and a <= r:
            count += 1
print(count)
