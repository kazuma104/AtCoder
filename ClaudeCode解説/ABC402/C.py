import sys
input = sys.stdin.readline

N, M = map(int, input().split())
dishes = [[] for _ in range(N + 1)]  # 食材 -> 使っている料理
rest = []
for i in range(M):
    K, *A = map(int, input().split())
    rest.append(K)
    for a in A:
        dishes[a].append(i)
ans = 0
for b in map(int, input().split()):
    for i in dishes[b]:
        rest[i] -= 1
        if rest[i] == 0:
            ans += 1
    print(ans)
