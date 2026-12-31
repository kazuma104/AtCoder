N = int(input())
A = [input() for _ in range(N)]
best = ""
for i in range(N):
    for j in range(N):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx != 0 or dy != 0:
                    s = "".join(A[(i + dx * k) % N][(j + dy * k) % N] for k in range(N))
                    best = max(best, s)
print(best)
