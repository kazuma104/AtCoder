N, D = map(int, input().split())
A = list(map(int, input().split()))
if D == 0:
    print(N - len(set(A)))
else:
    TOP = 10**6 + 1
    count = [0] * TOP
    for a in A:
        count[a] += 1
    left = 0  # 残せる個数
    for r in range(min(D, TOP)):
        keep = skip = 0
        for x in range(r, TOP, D):
            keep, skip = skip + count[x], max(keep, skip)
        left += max(keep, skip)
    print(N - left)
