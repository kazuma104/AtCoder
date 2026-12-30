from bisect import bisect_left

N = int(input())
tail = []  # tail[k] = 長さ k+1 の増加列の、最後の値の最小値
for _ in range(N):
    c = int(input())
    pos = bisect_left(tail, c)
    if pos == len(tail):
        tail.append(c)
    else:
        tail[pos] = c

print(N - len(tail))
