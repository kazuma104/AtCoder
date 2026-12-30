import sys
input = sys.stdin.readline

N = int(input())
first = [0] * (N + 1)  # 味ごとの一番
second = [0] * (N + 1)  # 味ごとの二番
for _ in range(N):
    f, s = map(int, input().split())
    if s > first[f]:
        first[f], second[f] = s, first[f]
    elif s > second[f]:
        second[f] = s
same = max(a + b // 2 for a, b in zip(first, second))
best = sorted(first, reverse=True)
print(max(same, best[0] + best[1]))
