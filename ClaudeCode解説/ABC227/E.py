from collections import defaultdict

S = input()
K = int(input())
place = {c: [i for i, x in enumerate(S) if x == c] for c in "KEY"}
nk, ne, ny = (len(place[c]) for c in "KEY")


def cost(used, char):
    # 次に char を置くための、入れ替えの回数
    p = place[char][used[char]]
    # p より前で、まだ使っていない文字の数
    return sum(1 for c in "KEY" for q in place[c][used[c]:] if q < p)


dp = defaultdict(lambda: defaultdict(int))  # dp[(a, b, c)][回数]
dp[0, 0, 0][0] = 1
for a in range(nk + 1):
    for b in range(ne + 1):
        for c in range(ny + 1):
            used = {"K": a, "E": b, "Y": c}
            for char, to, ok in (("K", (a + 1, b, c), a < nk),
                                 ("E", (a, b + 1, c), b < ne),
                                 ("Y", (a, b, c + 1), c < ny)):
                if ok:
                    d = cost(used, char)
                    for x, ways in dp[a, b, c].items():
                        if x + d <= K:
                            dp[to][x + d] += ways
print(sum(dp[nk, ne, ny].values()))
