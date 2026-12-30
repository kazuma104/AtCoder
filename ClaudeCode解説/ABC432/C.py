N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
W = Y * min(A)
ans = 0
for a in A:
    rest = W - X * a
    if rest < 0 or rest % (Y - X) != 0:
        print(-1)
        break
    ans += rest // (Y - X)
else:
    print(ans)
