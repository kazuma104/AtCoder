N, M, Q = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]
items.sort(key=lambda item: -item[1])  # 価値の高い順
X = list(map(int, input().split()))

for _ in range(Q):
    l, r = map(int, input().split())
    boxes = sorted(X[:l - 1] + X[r:])
    used = [False] * N
    total = 0
    for box in boxes:
        for i, (w, v) in enumerate(items):
            if not used[i] and w <= box:
                used[i] = True
                total += v
                break
    print(total)
