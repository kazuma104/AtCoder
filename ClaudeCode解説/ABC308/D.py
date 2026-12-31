def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    following = {"s": "n", "n": "u", "u": "k", "k": "e", "e": "s"}
    if S[0][0] != "s":
        print("No")
        return
    seen = [[False] * W for _ in range(H)]
    seen[0][0] = True
    queue = [(0, 0)]
    for i, j in queue:
        c = following[S[i][j]]
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < H and 0 <= b < W and S[a][b] == c and not seen[a][b]:
                seen[a][b] = True
                queue.append((a, b))
    print("Yes" if seen[-1][-1] else "No")


main()
