N, K = input().split()
K = int(K)

dp = {}  # N より小さいと決まった数の、積 → 個数
same = 1  # N と同じ部分の積
for i, c in enumerate(N):
    top = int(c)
    new = {}
    for product, count in dp.items():
        for d in range(10):
            p = min(product * d, K + 1)
            new[p] = new.get(p, 0) + count
    if i > 0:  # この桁から始まる
        for d in range(1, 10):
            p = min(d, K + 1)
            new[p] = new.get(p, 0) + 1
    for d in range(1 if i == 0 else 0, top):  # ここで N より小さくなる
        p = min(same * d, K + 1)
        new[p] = new.get(p, 0) + 1
    same = min(same * top, K + 1)
    dp = new

ans = sum(count for product, count in dp.items() if product <= K)
print(ans + (same <= K))
