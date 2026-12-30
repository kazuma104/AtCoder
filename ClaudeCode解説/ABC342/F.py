def main():
    N, L, D = map(int, input().split())
    p = [0.0] * (L + D + 1)
    p[0] = 1.0
    window = 0.0  # 直前の D 個のうち、L より小さい番号の p の合計
    for y in range(1, L + D):
        if y - 1 < L:
            window += p[y - 1]
        if y - 1 - D >= 0:
            window -= p[y - 1 - D]
        p[y] = window / D
    final = [0.0] * (N + 2)  # 最後の合計が y になる確率
    bust = 0.0  # y > N の確率
    for y in range(L, L + D):
        if y > N:
            bust += p[y]
        else:
            final[y] = p[y]
    stop = [bust] * (N + 1)
    for x in range(1, N + 1):
        stop[x] = stop[x - 1] + final[x - 1]
    win = [0.0] * (N + D + 2)
    window = 0.0
    for x in range(N, -1, -1):
        # window = win[x+1] + … + win[x+D]
        window += win[x + 1] - win[x + D + 1]
        win[x] = max(stop[x], window / D)
    print(f"{win[0]:.15f}")


main()
