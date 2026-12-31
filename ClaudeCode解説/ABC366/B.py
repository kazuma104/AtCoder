N = int(input())
S = [input() for _ in range(N)]
M = max(len(s) for s in S)
S = [s.ljust(M, "*") for s in S[::-1]]
for col in zip(*S):
    print("".join(col).rstrip("*"))
