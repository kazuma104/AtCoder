N = int(input())
P = [input().split() for _ in range(N)]
ok = True
for i in range(N):
    others = {w for j in range(N) if j != i for w in P[j]}
    if P[i][0] in others and P[i][1] in others:
        ok = False
print("Yes" if ok else "No")
