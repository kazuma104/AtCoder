import sys
input = sys.stdin.readline

N, M = map(int, input().split())
solved = [False] * (N + 1)
wrong = [0] * (N + 1)
correct = penalty = 0
for _ in range(M):
    p, result = input().split()
    p = int(p)
    if solved[p]:
        continue
    if result == "AC":
        solved[p] = True
        correct += 1
        penalty += wrong[p]
    else:
        wrong[p] += 1
print(correct, penalty)
