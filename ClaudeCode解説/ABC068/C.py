import sys
input = sys.stdin.readline

N, M = map(int, input().split())
from_start = set()
from_goal = set()
for _ in range(M):
    a, b = map(int, input().split())
    if a == 1:
        from_start.add(b)
    if b == N:
        from_goal.add(a)
print("POSSIBLE" if from_start & from_goal else "IMPOSSIBLE")
