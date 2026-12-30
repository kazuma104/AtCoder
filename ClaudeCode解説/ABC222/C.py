N, M = map(int, input().split())
hands = [input() for _ in range(2 * N)]
players = [[0, i] for i in range(2 * N)]  # [-勝った数, 番号]
win = {("G", "C"), ("C", "P"), ("P", "G")}
for j in range(M):
    players.sort()
    for k in range(0, 2 * N, 2):
        a, b = players[k], players[k + 1]
        x, y = hands[a[1]][j], hands[b[1]][j]
        if (x, y) in win:
            a[0] -= 1
        elif (y, x) in win:
            b[0] -= 1
players.sort()
for _, i in players:
    print(i + 1)
