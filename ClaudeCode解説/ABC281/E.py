def main():
    N, M, K = map(int, input().split())
    A = list(map(int, input().split()))
    rank = [0] * N
    for r, i in enumerate(sorted(range(N), key=A.__getitem__), 1):
        rank[i] = r
    count = [0] * (N + 1)
    total = [0] * (N + 1)
    top = 1 << (N.bit_length() - 1)

    def add(i, c):
        a = A[i] * c
        j = rank[i]
        while j <= N:
            count[j] += c
            total[j] += a
            j += j & -j

    ans = []
    for i in range(N):
        add(i, 1)
        if i >= M:
            add(i - M, -1)
        if i >= M - 1:
            place = 0
            rest = K
            s = 0
            step = top
            while step:  # K 個を超えない所まで進む
                j = place + step
                if j <= N and count[j] <= rest:
                    place = j
                    rest -= count[j]
                    s += total[j]
                step >>= 1
            ans.append(s)
    print(*ans)


main()
