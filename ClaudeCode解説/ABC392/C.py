N = int(input())
P = [0] + list(map(int, input().split()))
Q = [0] + list(map(int, input().split()))
who = [0] * (N + 1)
for i in range(1, N + 1):
    who[Q[i]] = i
print(*[Q[P[who[i]]] for i in range(1, N + 1)])
