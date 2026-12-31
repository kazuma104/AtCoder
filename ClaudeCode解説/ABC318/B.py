N = int(input())
s = set()
for _ in range(N):
    A, B, C, D = map(int, input().split())
    for x in range(A, B):
        for y in range(C, D):
            s.add((x, y))
print(len(s))
