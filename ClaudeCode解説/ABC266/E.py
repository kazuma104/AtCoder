N = int(input())
E = 0
for _ in range(N):
    E = sum(max(x, E) for x in range(1, 7)) / 6
print(E)
