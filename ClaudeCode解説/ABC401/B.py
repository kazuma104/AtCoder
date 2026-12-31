N = int(input())
on = False
ans = 0
for _ in range(N):
    s = input()
    if s == "login":
        on = True
    elif s == "logout":
        on = False
    elif s == "private" and not on:
        ans += 1
print(ans)
