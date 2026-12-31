N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
place = {x: i for i, x in enumerate(sorted(A + B), 1)}
print(*[place[a] for a in A])
print(*[place[b] for b in B])
