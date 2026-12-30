N, Ma, Mb = map(int, input().split())

cost = {}  # cost[d の合計] = 最小の費用(1つ以上買った場合)
for _ in range(N):
    a, b, c = map(int, input().split())
    d = a * Mb - b * Ma
    new = dict(cost)
    new[d] = min(new.get(d, 10**9), c)  # この薬品だけを買う
    for total, money in cost.items():
        key = total + d
        new[key] = min(new.get(key, 10**9), money + c)
    cost = new

print(cost.get(0, -1))
