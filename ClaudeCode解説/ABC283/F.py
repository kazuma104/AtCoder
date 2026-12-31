def main():
    N = int(input())
    # 両端に、とても遠い数を置いておく
    P = [10**9] + list(map(int, input().split())) + [10**9]
    ans = []
    for i in range(1, N + 1):
        p = P[i]
        best = 10**9
        d = 1
        while d < best:
            if i - d > 0:
                t = P[i - d] - p
                if t < 0:
                    t = -t
                if t + d < best:
                    best = t + d
            if i + d <= N:
                t = P[i + d] - p
                if t < 0:
                    t = -t
                if t + d < best:
                    best = t + d
            d += 1
        ans.append(best)
    print(*ans)


main()
