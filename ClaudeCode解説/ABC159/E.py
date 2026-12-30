H, W, K = map(int, input().split())
S = [input() for _ in range(H)]

# total[i][j] = j 列目の、上から i 行分の白の個数
total = [[0] * W]
for row in S:
    total.append([t + (c == "1") for t, c in zip(total[-1], row)])

best = H + W
for cut in range(1 << (H - 1)):
    lines = [0] + [i + 1 for i in range(H - 1) if cut >> i & 1] + [H]
    groups = [[b - a for a, b in zip(total[top], total[bottom])] for top, bottom in zip(lines, lines[1:])]
    cuts = len(groups) - 1
    now = [0] * len(groups)
    for column in zip(*groups):
        new = [a + b for a, b in zip(now, column)]
        if max(new) > K:  # この列の前で切る
            cuts += 1
            new = list(column)
            if max(new) > K:  # 1列だけでも超える
                cuts = H + W
                break
        now = new
    best = min(best, cuts)
print(best)
