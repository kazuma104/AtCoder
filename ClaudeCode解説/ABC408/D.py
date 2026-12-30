for _ in range(int(input())):
    N = int(input())
    S = input()
    now = best = 0
    for c in S:
        now += 1 if c == "1" else -1
        if now < 0:
            now = 0
        best = max(best, now)
    print(S.count("1") - best)
