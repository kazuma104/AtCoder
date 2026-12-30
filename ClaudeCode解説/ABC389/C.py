import sys
input = sys.stdin.readline

head = [0]  # 次に加えるヘビの頭の座標も、最後に入れておく
first = 0
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        head.append(head[-1] + q[1])
    elif q[0] == 2:
        first += 1
    else:
        print(head[first + q[1] - 1] - head[first])
