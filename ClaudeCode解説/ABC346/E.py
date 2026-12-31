import sys
input = sys.stdin.readline

H, W, M = map(int, input().split())
operations = [tuple(map(int, input().split())) for _ in range(M)]
done = [None, [False] * (H + 1), [False] * (W + 1)]
rest = [None, H, W]  # まだ出てきていない行と列の数
count = [0] * 200001
for t, a, x in reversed(operations):
    if done[t][a]:
        continue
    done[t][a] = True
    count[x] += rest[3 - t]
    rest[t] -= 1
count[0] += rest[1] * rest[2]
colors = [(x, c) for x, c in enumerate(count) if c > 0]
print(len(colors))
for x, c in colors:
    print(x, c)
