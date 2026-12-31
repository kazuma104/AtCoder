for _ in range(int(input())):
    D, K, X = map(int, input().split())
    size = [1]
    for _ in range(D):
        size.append(size[-1] * K + 1)
    ans = 10**18
    for d in range(D + 1):
        if size[d] < X:
            continue
        cuts = 0 if d == D else 1
        rest = size[d] - X
        for i in range(d - 1, -1, -1):
            cuts += rest // size[i]
            rest %= size[i]
        ans = min(ans, cuts)
    print(ans)
