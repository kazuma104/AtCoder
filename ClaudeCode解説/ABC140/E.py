N = int(input())
P = list(map(int, input().split()))
place = [0] * (N + 1)
for i, v in enumerate(P, start=1):
    place[v] = i

# 位置 1〜N。0 と N+1 は端の印
left = [max(0, i - 1) for i in range(N + 2)]
right = [min(N + 1, i + 1) for i in range(N + 2)]

total = 0
for v in range(1, N + 1):
    p = place[v]
    l1, r1 = left[p], right[p]
    l2, r2 = left[l1], right[r1]
    count = (l1 - l2) * (r1 - p) + (r2 - r1) * (p - l1)
    total += v * count
    right[l1] = r1  # p を消す
    left[r1] = l1
print(total)
