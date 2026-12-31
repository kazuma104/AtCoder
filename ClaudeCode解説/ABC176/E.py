import sys
input = sys.stdin.readline

H, W, M = map(int, input().split())
row = [0] * (H + 1)
col = [0] * (W + 1)
targets = []
for _ in range(M):
    h, w = map(int, input().split())
    row[h] += 1
    col[w] += 1
    targets.append((h, w))

R, C = max(row), max(col)
crossings = row.count(R) * col.count(C)
filled = sum(1 for h, w in targets if row[h] == R and col[w] == C)
print(R + C - (1 if filled == crossings else 0))
