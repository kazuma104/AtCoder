import sys
from bisect import bisect_left
input = sys.stdin.readline

N = int(input())
boxes = [tuple(map(int, input().split())) for _ in range(N)]
boxes.sort(key=lambda box: (box[0], -box[1]))  # w が同じなら h の大きい順

tail = []
for w, h in boxes:
    pos = bisect_left(tail, h)
    if pos == len(tail):
        tail.append(h)
    else:
        tail[pos] = h
print(len(tail))
