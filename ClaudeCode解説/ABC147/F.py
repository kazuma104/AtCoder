from collections import defaultdict

N, X, D = map(int, input().split())

if D == 0:
    print(1 if X == 0 else N + 1)
else:
    if D < 0:
        X, D = -X, -D
    groups = defaultdict(list)  # 余り → 区間のリスト
    for k in range(N + 1):
        q, r = divmod(k * X, D)
        smallest = k * (k - 1) // 2
        largest = k * (2 * N - k - 1) // 2
        groups[r].append((q + smallest, q + largest))

    ans = 0
    for sections in groups.values():
        sections.sort()
        end = -10**20  # 今まで数えた右端
        for l, r in sections:
            if r > end:
                ans += r - max(l, end + 1) + 1
                end = r
    print(ans)
