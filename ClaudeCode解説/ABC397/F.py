def main():
    N = int(input())
    A = list(map(int, input().split()))
    # right[j] = j 番目（0 から）から最後までの種類数
    right = [0] * (N + 1)
    seen = [False] * (N + 1)
    for i in range(N - 1, -1, -1):
        right[i] = right[i + 1] + (not seen[A[i]])
        seen[A[i]] = True
    size = 1
    while size < N + 1:
        size *= 2
    LOW = -(1 << 40)
    top = [LOW] * (2 * size)  # 区間の最大（自分に残した足し算も含む）
    add = [0] * (2 * size)
    last = [0] * (N + 1)  # 最後に出た場所（1 から。なければ 0）
    left = 0  # 先頭から j-1 個の種類数
    best = 0
    for j in range(1, N):  # 真ん中の右はしが j 個目
        a = A[j - 1]
        # i = j - 1 を使えるようにする（真ん中は A_j だけになる）
        if j >= 2:
            v = j - 1 + size
            x = left  # この後、区間 [p, j-1] に 1 を足す
            w = v >> 1
            while w:
                x -= add[w]
                w >>= 1
            top[v] = x
            v >>= 1
            while v:
                y = top[2 * v]
                if top[2 * v + 1] > y:
                    y = top[2 * v + 1]
                top[v] = y + add[v]
                v >>= 1
        l, r = last[a] + size, j + size
        l0, r0 = l, r - 1
        while l < r:
            if l & 1:
                top[l] += 1
                add[l] += 1
                l += 1
            if r & 1:
                r -= 1
                top[r] += 1
                add[r] += 1
            l >>= 1
            r >>= 1
        for v in (l0 >> 1, r0 >> 1):
            while v:
                y = top[2 * v]
                if top[2 * v + 1] > y:
                    y = top[2 * v + 1]
                top[v] = y + add[v]
                v >>= 1
        if j >= 2 and top[1] + right[j] > best:
            best = top[1] + right[j]
        if last[a] == 0:
            left += 1
        last[a] = j
    print(best)


main()
