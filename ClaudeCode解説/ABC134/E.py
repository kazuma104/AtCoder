import sys
from bisect import bisect_right
input = sys.stdin.readline

N = int(input())
last = []  # 色ごとの、最後の数の符号を変えたもの（小さい順）
for _ in range(N):
    a = -int(input())
    i = bisect_right(last, a)  # 最後の数が a より小さい色のうち、一番大きいもの
    if i == len(last):
        last.append(a)
    else:
        last[i] = a
print(len(last))
