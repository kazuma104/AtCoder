N, X = map(int, input().split())
A = list(map(int, input().split()))
ans = -1
for s in range(101):
    B = A + [s]
    if sum(B) - max(B) - min(B) >= X:
        ans = s
        break
print(ans)
