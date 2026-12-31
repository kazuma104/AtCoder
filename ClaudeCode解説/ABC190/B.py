N, S, D = map(int, input().split())
ok = False
for _ in range(N):
    X, Y = map(int, input().split())
    if X < S and Y > D:
        ok = True
print("Yes" if ok else "No")
