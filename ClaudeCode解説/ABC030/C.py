from bisect import bisect_left

N, M = map(int, input().split())
X, Y = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

now = 0
count = 0
while True:
    i = bisect_left(a, now)  # now 以上で最初の便
    if i == N:
        break
    now = a[i] + X
    j = bisect_left(b, now)
    if j == M:
        break
    now = b[j] + Y
    count += 1
print(count)
