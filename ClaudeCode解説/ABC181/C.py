from itertools import combinations

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
answer = "No"
for (ax, ay), (bx, by), (cx, cy) in combinations(P, 3):
    if (bx - ax) * (cy - ay) == (cx - ax) * (by - ay):
        answer = "Yes"
        break
print(answer)
