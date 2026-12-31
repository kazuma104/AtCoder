N, M = map(int, input().split())
total = [0] * (M + 1)
cnt = [0] * (M + 1)
for _ in range(N):
    a, b = map(int, input().split())
    total[a] += b
    cnt[a] += 1
for k in range(1, M + 1):
    print(total[k] / cnt[k])
