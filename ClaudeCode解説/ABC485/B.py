N, M = map(int, input().split())
S = [input() for _ in range(N)]
for i in range(N):
    if "o" not in S[i]:
        print("Faucet", i + 1)
for j, c in enumerate(zip(*S), 1):
    if "o" not in c:
        print("Drain", j)
