import sys
input = sys.stdin.readline

N = int(input())
A = [[int(x) - 1 for x in input().split()] for _ in range(N)]

position = [0] * N  # 次は何番目の相手か
check = list(range(N))  # 今日調べる人
days = 0
played = 0
while check:
    today = []
    used = set()
    for i in check:
        if i in used or position[i] == N - 1:
            continue
        j = A[i][position[i]]
        if position[j] < N - 1 and A[j][position[j]] == i:
            today += [i, j]
            used.add(i)
            used.add(j)
    for i in today:  # 全部決まってから進める
        position[i] += 1
    if today:
        days += 1
        played += len(today) // 2
    check = today
print(days if played == N * (N - 1) // 2 else -1)
