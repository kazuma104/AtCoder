from itertools import permutations

N = int(input())
A = list(map(int, input().split()))
count = [[0] * 5 for _ in range(5)]
for a, b in zip(A, sorted(A)):
    count[a][b] += 1
ans = 0
for length in (2, 3, 4):
    for p in permutations(range(1, 5), length):
        arrows = [(p[i], p[(i + 1) % length]) for i in range(length)]
        k = min(count[a][b] for a, b in arrows)
        for a, b in arrows:
            count[a][b] -= k
        ans += k * (length - 1)
print(ans)
