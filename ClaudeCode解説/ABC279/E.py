N, M = map(int, input().split())
A = list(map(int, input().split()))
# place[i] = 横棒 i の手前での場所
place = []
p = 1
for a in A:
    place.append(p)
    if p == a:
        p = a + 1
    elif p == a + 1:
        p = a

goal = list(range(N + 2))
ans = [0] * M
for i in range(M - 1, -1, -1):  # 下から
    ans[i] = goal[place[i]]
    a = A[i]
    goal[a], goal[a + 1] = goal[a + 1], goal[a]
print("\n".join(map(str, ans)))
