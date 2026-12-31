from bisect import bisect_right

N = int(input())
kinds = sorted(set(map(int, input().split())))
low, high = 0, N + 1  # low 巻は読める、high 巻は読めない
while high - low > 1:
    k = (low + high) // 2
    d = bisect_right(kinds, k)
    if (N - d) // 2 >= k - d:
        low = k
    else:
        high = k
print(low)
