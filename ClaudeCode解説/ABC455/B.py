H, W = map(int, input().split())
S = [input() for _ in range(H)]
ans = 0
for a in range(H):
    for b in range(a + 1, H + 1):
        for c in range(W):
            for d in range(c + 1, W + 1):
                t = "".join(r[c:d] for r in S[a:b])
                if t == t[::-1]:
                    ans += 1
print(ans)
