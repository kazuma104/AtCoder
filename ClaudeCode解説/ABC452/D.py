def main():
    S = input()
    T = input()
    n = len(T)
    places = {c: [] for c in "abcdefghijklmnopqrstuvwxyz"}
    for k in range(n, 0, -1):  # 大きい方から
        places[T[k - 1]].append(k)
    start = [0] * (n + 1)
    ans = 0
    for r, c in enumerate(S, 1):
        start[0] = r
        for k in places[c]:
            start[k] = start[k - 1]
        ans += r - start[n]
    print(ans)


main()
