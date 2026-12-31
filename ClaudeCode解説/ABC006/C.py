N, M = map(int, input().split())

rest = M - 2 * N  # 全員が大人のときより多い足の数
baby = rest // 2
old = rest % 2
adult = N - baby - old

if rest < 0 or adult < 0:
    print(-1, -1, -1)
else:
    print(adult, old, baby)
