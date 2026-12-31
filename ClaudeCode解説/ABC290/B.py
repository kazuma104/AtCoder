N, K = map(int, input().split())
ans = ""
for c in input():
    if c == "o" and K > 0:
        ans += "o"
        K -= 1
    else:
        ans += "x"
print(ans)
