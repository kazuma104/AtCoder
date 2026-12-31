N = int(input())
S = [input() for _ in range(N)]
for r in ["AC", "WA", "TLE", "RE"]:
    print(r, "x", S.count(r))
