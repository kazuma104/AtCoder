N, M = map(int, input().split())
A = input().split()
for b in input().split():
    if b in A:
        A.remove(b)
print(*A)
