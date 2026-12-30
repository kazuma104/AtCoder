import sys
input = sys.stdin.readline

N = int(input())
Q = int(input())
cards = {}
boxes = {}
for _ in range(Q):
    query = list(map(int, input().split()))
    if query[0] == 1:
        _, i, j = query
        cards.setdefault(j, []).append(i)
        boxes.setdefault(i, set()).add(j)
    elif query[0] == 2:
        print(*sorted(cards[query[1]]))
    else:
        print(*sorted(boxes[query[1]]))
