from itertools import combinations

N, M, P, Q, R = map(int, input().split())
happy = [[0] * M for _ in range(N)]  # happy[女子][男子]
for _ in range(R):
    x, y, z = map(int, input().split())
    happy[x - 1][y - 1] = z

best = 0
for girls in combinations(range(N), P):
    # 男子ごとの、得られる幸福度の合計
    boys = [sum(col) for col in zip(*(happy[g] for g in girls))]
    boys.sort(reverse=True)
    best = max(best, sum(boys[:Q]))
print(best)
