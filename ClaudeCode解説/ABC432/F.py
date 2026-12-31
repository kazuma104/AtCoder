def main():
    N = int(input())
    A = list(map(int, input().split()))
    if sum(A) % N != 0:
        print(-1)
        return
    m = sum(A) // N
    D = [a - m for a in A]
    total = [0]
    for d in D:
        total += [t + d for t in total]
    full = (1 << N) - 1
    dp = [0] * (full + 1)
    for s in range(1, full + 1):
        best = 0
        x = s
        while x:
            y = x & (x - 1)
            c = dp[s ^ x ^ y]  # 一番下の 1 を除いた集合
            if c > best:
                best = c
            x = y
        if total[s] == 0:
            best += 1
        dp[s] = best
    # 逆にたどって、グループに分ける
    groups = []
    s = full
    while s:
        if total[s] == 0:
            groups.append([])
        want = dp[s] - (total[s] == 0)
        for i in range(N):
            if s >> i & 1 and dp[s ^ (1 << i)] == want:
                groups[-1].append(i)
                s ^= 1 << i
                break
    out = []
    for g in groups:
        give = [i for i in g if D[i] > 0]
        take = [i for i in g if D[i] < 0]
        while give:
            x, y = give[-1], take[-1]
            z = min(D[x], -D[y])
            out.append((x + 1, y + 1, z))
            D[x] -= z
            D[y] += z
            if D[x] == 0:
                give.pop()
            if D[y] == 0:
                take.pop()
    print(len(out))
    for x in out:
        print(*x)


main()
