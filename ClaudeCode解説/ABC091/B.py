N = int(input())
s = [input() for _ in range(N)]
M = int(input())
t = [input() for _ in range(M)]
print(max(0, max(s.count(x) - t.count(x) for x in s)))
