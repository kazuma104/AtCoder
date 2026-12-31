N, M = map(int, input().split())
ans = 0
for h in map(int, input().split()):
    if M < h:
        break
    M -= h
    ans += 1
print(ans)
