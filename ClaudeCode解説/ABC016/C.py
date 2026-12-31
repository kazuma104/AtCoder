N, M = map(int, input().split())
friends = [set() for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    friends[a - 1].add(b - 1)
    friends[b - 1].add(a - 1)

for i in range(N):
    found = set()
    for f in friends[i]:
        found |= friends[f]  # 友達の友達を集める
    found -= friends[i]  # 直接の友達を除く
    found.discard(i)  # 自分を除く
    print(len(found))
