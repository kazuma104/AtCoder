N, M = map(int, input().split())
S = input()
ans = 0
for part in S.split("0"):
    ans = max(ans, part.count("2") + max(0, part.count("1") - M))
print(ans)
