N = int(input())
A = list(map(int, input().split()))
W = list(map(int, input().split()))
heaviest = [0] * (N + 1)
for a, w in zip(A, W):
    heaviest[a] = max(heaviest[a], w)
print(sum(W) - sum(heaviest))
