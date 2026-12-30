N = int(input())
count = [[0] * 10 for _ in range(10)]
for x in range(1, N + 1):
    s = str(x)
    count[int(s[0])][int(s[-1])] += 1
print(sum(count[a][b] * count[b][a] for a in range(10) for b in range(10)))
