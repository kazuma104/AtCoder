N, M = map(int, input().split())
A = list(map(int, input().split()))
S = [input() for _ in range(N)]
score = [i + 1 + sum(a for a, c in zip(A, S[i]) if c == "o") for i in range(N)]
for i in range(N):
    goal = max(score[:i] + score[i + 1:])
    rest = sorted((a for a, c in zip(A, S[i]) if c == "x"), reverse=True)
    now = score[i]
    count = 0
    while now <= goal:
        now += rest[count]
        count += 1
    print(count)
