N = int(input())
P = list(map(int, input().split()))
votes = [0] * N
for i, p in enumerate(P):
    for d in (-1, 0, 1):
        votes[(p - i + d) % N] += 1
print(max(votes))
