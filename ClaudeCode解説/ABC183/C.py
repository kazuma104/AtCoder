from itertools import permutations

N, K = map(int, input().split())
T = [list(map(int, input().split())) for _ in range(N)]
count = 0
for order in permutations(range(1, N)):
    now = 0
    time = 0
    for city in order:
        time += T[now][city]
        now = city
    time += T[now][0]  # 都市 1 に戻る
    if time == K:
        count += 1
print(count)
