from itertools import product

N, *target = map(int, input().split())
bamboo = [int(input()) for _ in range(N)]

best = float("inf")
for use in product(range(4), repeat=N):  # 0, 1, 2 = A, B, C 用、3 = 使わない
    length = [0] * 4
    count = [0] * 4
    for u, l in zip(use, bamboo):
        length[u] += l
        count[u] += 1
    if 0 in count[:3]:
        continue
    cost = sum(abs(length[i] - target[i]) + 10 * (count[i] - 1) for i in range(3))
    best = min(best, cost)
print(best)
