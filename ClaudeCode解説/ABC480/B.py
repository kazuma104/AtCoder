N, M = map(int, input().split())
S = [input() for _ in range(N)]
c = [0] * N
for _ in range(M):
    t = input()
    if t in S:
        c[S.index(t)] += 1
    else:
        P = [i for i in range(N)
             if len(S[i]) == len(t) and sum(a != b for a, b in zip(S[i], t)) == 1]
        if len(P) == 1:
            c[P[0]] += 1
for x in c:
    print(x)
