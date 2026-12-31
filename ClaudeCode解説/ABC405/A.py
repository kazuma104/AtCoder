R, X = map(int, input().split())
if X == 1:
    ok = 1600 <= R <= 2999
else:
    ok = 1200 <= R <= 2399
print("Yes" if ok else "No")
