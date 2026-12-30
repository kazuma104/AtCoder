N, M = map(int, input().split())
rules = [input().split() for _ in range(M)]

answer = -1
for x in range(1000):
    s = str(x)
    if len(s) == N and all(s[int(p) - 1] == c for p, c in rules):
        answer = x
        break
print(answer)
