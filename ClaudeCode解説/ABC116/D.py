import sys
input = sys.stdin.readline

N, K = map(int, input().split())
sushi = sorted((tuple(map(int, input().split())) for _ in range(N)), key=lambda s: -s[1])

used = set()  # 選んだ種類
extra = []  # 外してもよい寿司（同じ種類の2個目以降）
total = 0
for t, d in sushi[:K]:
    total += d
    if t in used:
        extra.append(d)
    else:
        used.add(t)

best = total + len(used) ** 2
for t, d in sushi[K:]:
    if not extra:
        break
    if t not in used:  # 新しい種類を入れて、1つ外す
        used.add(t)
        total += d - extra.pop()
        best = max(best, total + len(used) ** 2)
print(best)
