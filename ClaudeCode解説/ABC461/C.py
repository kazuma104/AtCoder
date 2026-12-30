import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, K, M = data[:3]
jewels = sorted(zip(data[4::2], data[3::2]), reverse=True)
seen = set()
best = []  # 代表（高い順）
others = []
for v, c in jewels:
    if c in seen:
        others.append(v)
    else:
        seen.add(c)
        best.append(v)
rest = sorted(others + best[M:], reverse=True)
print(sum(best[:M]) + sum(rest[:K - M]))
