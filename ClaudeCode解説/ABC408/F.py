def main():
    N, D, R = map(int, input().split())
    H = list(map(int, input().split()))
    where = [0] * (N + 1)
    for i, h in enumerate(H):
        where[h] = i
    size = 1
    while size < N:
        size *= 2
    tree = [-1] * (2 * size)
    f = [0] * N
    ans = 0
    for h in range(1, N + 1):
        if h > D:
            j = where[h - D]
            x = f[j]
            v = j + size
            while v and tree[v] < x:
                tree[v] = x
                v >>= 1
        i = where[h]
        l = max(0, i - R) + size
        r = min(N, i + R + 1) + size
        best = -1
        while l < r:
            if l & 1:
                if tree[l] > best:
                    best = tree[l]
                l += 1
            if r & 1:
                r -= 1
                if tree[r] > best:
                    best = tree[r]
            l >>= 1
            r >>= 1
        f[i] = best + 1
        if best >= ans:
            ans = best + 1
    print(ans)


main()
