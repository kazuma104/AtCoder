N = int(input())
P = list(map(int, input().split()))
Q = [0] * (N + 1)
for i, p in enumerate(P, 1):
    Q[p] = i
print(*Q[1:])
