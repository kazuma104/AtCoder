N = int(input())
ans = 0
s = 0
for a in map(int, input().split()):
    ans += s * a
    s += a
print(ans)
