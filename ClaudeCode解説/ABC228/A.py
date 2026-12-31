S, T, X = map(int, input().split())
if S < T:
    on = S <= X < T
else:
    on = X >= S or X < T
print("Yes" if on else "No")
