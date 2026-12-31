from collections import Counter

N = int(input())
times = Counter()  # times[p] = N! に素数 p が入っている回数
for x in range(2, N + 1):
    p = 2
    while x > 1:
        while x % p == 0:
            times[p] += 1
            x //= p
        p += 1


def c(k):
    # k 回以上入っている素数の個数
    return sum(1 for t in times.values() if t >= k)


ans = c(74)
ans += c(24) * (c(2) - 1)
ans += c(14) * (c(4) - 1)
ans += c(4) * (c(4) - 1) // 2 * (c(2) - 2)
print(ans)
