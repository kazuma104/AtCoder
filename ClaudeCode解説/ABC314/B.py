N = int(input())
bets = []
for _ in range(N):
    C = int(input())
    bets.append(set(map(int, input().split())))
X = int(input())
hit = [i for i in range(N) if X in bets[i]]
m = min((len(bets[i]) for i in hit), default=0)
ans = [i + 1 for i in hit if len(bets[i]) == m]
print(len(ans))
print(*ans)
