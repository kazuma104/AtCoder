N, S = map(int, input().split())
cards = [tuple(map(int, input().split())) for _ in range(N)]
can = [[False] * (S + 1) for _ in range(N + 1)]
can[0][0] = True
for i, (a, b) in enumerate(cards):
    for s in range(S + 1):
        if can[i][s]:
            for x in (a, b):
                if s + x <= S:
                    can[i + 1][s + x] = True
if not can[N][S]:
    print("No")
else:
    print("Yes")
    answer = []
    s = S
    for i in range(N - 1, -1, -1):  # 最後のカードからもどる
        a, b = cards[i]
        if s >= a and can[i][s - a]:
            answer.append("H")
            s -= a
        else:
            answer.append("T")
            s -= b
    print("".join(reversed(answer)))
