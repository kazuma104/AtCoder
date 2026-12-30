import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
front = [0] * (N + 1)
back = [0] * (N + 1)
for _ in range(Q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        x, y = query[1:]
        back[x] = y
        front[y] = x
    elif query[0] == 2:
        x, y = query[1:]
        back[x] = 0
        front[y] = 0
    else:
        x = query[1]
        while front[x]:  # 先頭まで戻る
            x = front[x]
        train = []
        while x:
            train.append(x)
            x = back[x]
        print(len(train), *train)
