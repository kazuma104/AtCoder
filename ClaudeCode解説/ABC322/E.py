def main():
    N, K, P = map(int, input().split())
    dp = {(0,) * K: 0}
    for _ in range(N):
        c, *A = map(int, input().split())
        new = dict(dp)
        for state, cost in dp.items():
            t = tuple([min(P, s + a) for s, a in zip(state, A)])
            if new.get(t, 10**18) > cost + c:
                new[t] = cost + c
        dp = new
    print(dp.get((P,) * K, -1))


main()
