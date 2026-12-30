N, X, Y = map(int, input().split())
A = list(map(int, input().split()))
bad = last_x = last_y = -1
ans = 0
for i, a in enumerate(A):
    if a > X or a < Y:
        bad = i
    if a == X:
        last_x = i
    if a == Y:
        last_y = i
    ans += max(0, min(last_x, last_y) - bad)
print(ans)
