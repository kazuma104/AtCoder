from itertools import permutations

N, M = map(int, input().split())
first = [tuple(map(int, input().split())) for _ in range(M)]
second = set()
for _ in range(M):
    c, d = map(int, input().split())
    second.add((c, d))
    second.add((d, c))

answer = "No"
for P in permutations(range(1, N + 1)):
    if all((P[a - 1], P[b - 1]) in second for a, b in first):
        answer = "Yes"
        break
print(answer)
