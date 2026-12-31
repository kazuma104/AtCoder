import sys
input = sys.stdin.readline

N, M = map(int, input().split())
tubes = []
for _ in range(M):
    input()
    tubes.append(list(map(int, input().split()))[::-1])  # 末尾が一番上

place = [-1] * (N + 1)  # 色ごとの、一番上に出ている筒
check = list(range(M))  # 一番上が新しくなった筒
removed = 0
while check:
    i = check.pop()
    if not tubes[i]:
        continue
    color = tubes[i][-1]
    if place[color] < 0:
        place[color] = i
    else:
        j = place[color]
        tubes[i].pop()
        tubes[j].pop()
        removed += 1
        check.append(i)
        check.append(j)
print("Yes" if removed == N else "No")
