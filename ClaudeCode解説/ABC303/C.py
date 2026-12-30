import sys
input = sys.stdin.readline

N, M, H, K = map(int, input().split())
S = input().strip()
items = set()
for _ in range(M):
    x, y = map(int, input().split())
    items.add((x, y))
move = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}
x = y = 0
ok = True
for c in S:
    dx, dy = move[c]
    x += dx
    y += dy
    H -= 1
    if H < 0:
        ok = False
        break
    if H < K and (x, y) in items:
        items.discard((x, y))
        H = K
print("Yes" if ok else "No")
