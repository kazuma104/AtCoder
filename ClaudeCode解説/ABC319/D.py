N, M = map(int, input().split())
L = list(map(int, input().split()))


def lines(W):
    count = 1
    now = -1
    for x in L:
        now += 1 + x
        if now > W:
            count += 1
            now = x
    return count


low, high = max(L) - 1, sum(L) + N
while high - low > 1:
    W = (low + high) // 2
    if lines(W) <= M:
        high = W
    else:
        low = W
print(high)
