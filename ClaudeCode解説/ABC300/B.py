H, W = map(int, input().split())
A = [input() for _ in range(H)]
B = [input() for _ in range(H)]
ok = False
for s in range(H):
    X = A[s:] + A[:s]
    for t in range(W):
        if [r[t:] + r[:t] for r in X] == B:
            ok = True
print("Yes" if ok else "No")
