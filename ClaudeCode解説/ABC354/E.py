def main():
    N = int(input())
    cards = [tuple(map(int, input().split())) for _ in range(N)]
    pairs = []
    for i in range(N):
        for j in range(i):
            if cards[i][0] == cards[j][0] or cards[i][1] == cards[j][1]:
                pairs.append(1 << i | 1 << j)
    win = bytearray(1 << N)
    for S in range(1 << N):
        for p in pairs:
            if S & p == p and not win[S ^ p]:
                win[S] = 1
                break
    print("Takahashi" if win[-1] else "Aoki")


main()
