import sys
from functools import cmp_to_key
input = sys.stdin.readline

N = int(input())
items = []
score = 0
for _ in range(N):
    x = d = 0
    for c in input().strip():
        if c == "X":
            x += 1
        else:
            d += int(c)
            score += x * int(c)  # 文字列の中だけの点数
    items.append((x, d))
items.sort(key=cmp_to_key(lambda a, b: b[0] * a[1] - a[0] * b[1]))
count = 0  # 今までの X の個数
for x, d in items:
    score += count * d
    count += x
print(score)
