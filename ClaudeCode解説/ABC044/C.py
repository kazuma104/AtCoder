from collections import defaultdict

N, A = map(int, input().split())
x = [int(v) - A for v in input().split()]

ways = {0: 1}
for v in x:
    new = defaultdict(int, ways)  # 選ばない場合
    for total, count in ways.items():
        new[total + v] += count  # 選ぶ場合
    ways = new
print(ways[0] - 1)  # 1枚も選ばない場合を除く
