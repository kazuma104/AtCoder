from itertools import accumulate

N, W = map(int, input().split())
groups = [[] for _ in range(4)]
for i in range(N):
    w, v = map(int, input().split())
    if i == 0:
        base = w
    groups[w - base].append(v)

# best[k][c] = 重さ base+k の品物から、価値の高い順に c 個選んだ合計
best = [[0] + list(accumulate(sorted(g, reverse=True))) for g in groups]

ans = 0
for a in range(len(best[0])):
    for b in range(len(best[1])):
        for c in range(len(best[2])):
            rest = W - a * base - b * (base + 1) - c * (base + 2)
            if rest < 0:
                break
            # 最後の種類は、入るだけ入れる
            d = min(rest // (base + 3), len(best[3]) - 1)
            ans = max(ans, best[0][a] + best[1][b] + best[2][c] + best[3][d])
print(ans)
