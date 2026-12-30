N = int(input())
d = [0] * (N + 1)
for a in range(1, N + 1):
    for x in range(a, N + 1, a):
        d[x] += 1
print(sum(d[i] * d[N - i] for i in range(1, N)))
