N = int(input())
P = []
for _ in range(N):
    c, l = input().split()
    P.append((c, int(l)))
if sum(l for c, l in P) > 100:
    print("Too Long")
else:
    print("".join(c * l for c, l in P))
