N = int(input())
trains = [tuple(map(int, input().split())) for _ in range(N - 1)]

for start in range(N):
    t = 0
    for C, S, F in trains[start:]:
        if t < S:
            t = S
        else:
            t = (t + F - 1) // F * F  # F の倍数に切り上げ
        t += C
    print(t)
