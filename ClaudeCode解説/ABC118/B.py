N, M = map(int, input().split())
cnt = [0] * (M + 1)
for _ in range(N):
    for a in list(map(int, input().split()))[1:]:
        cnt[a] += 1
print(cnt.count(N))
