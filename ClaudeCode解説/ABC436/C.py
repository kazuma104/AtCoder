import sys
input = sys.stdin.readline

N, M = map(int, input().split())
placed = set()
for _ in range(M):
    r, c = map(int, input().split())
    if all((r + i, c + j) not in placed for i in (-1, 0, 1) for j in (-1, 0, 1)):
        placed.add((r, c))
print(len(placed))
