N = int(input())
S = [input() for _ in range(N)]
m = max(map(len, S))
for s in S:
    d = "." * ((m - len(s)) // 2)
    print(d + s + d)
