n = int(input())
S = [input() for _ in range(n)]

ans = ""
for c in "abcdefghijklmnopqrstuvwxyz":
    ans += c * min(s.count(c) for s in S)
print(ans)
