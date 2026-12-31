N, X = map(int, input().split())
ways = {1: 1}
for _ in range(N):
    balls = list(map(int, input().split()))[1:]
    new = {}
    for p, w in ways.items():
        for a in balls:
            if p * a <= X:
                new[p * a] = new.get(p * a, 0) + w
    ways = new
print(ways.get(X, 0))
