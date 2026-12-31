N, Q = map(int, input().split())
A = list(range(1, N + 1))
for k in map(int, input().split()):
    A[:k] = [-x for x in A[:k][::-1]]
for x in A:
    print(x)
