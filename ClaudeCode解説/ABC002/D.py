N, M = map(int, input().split())
know = [[False] * N for _ in range(N)]
for _ in range(M):
    x, y = map(int, input().split())
    know[x - 1][y - 1] = know[y - 1][x - 1] = True

ans = 0
for bits in range(1 << N):
    members = [i for i in range(N) if (bits >> i) & 1]
    # 全部の2人組が知り合いか
    ok = all(know[a][b] for a in members for b in members if a < b)
    if ok:
        ans = max(ans, len(members))
print(ans)
