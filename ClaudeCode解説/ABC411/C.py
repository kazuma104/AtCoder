N, Q = map(int, input().split())
black = [0] * (N + 2)
ans = 0
out = []
for a in map(int, input().split()):
    k = black[a - 1] + black[a + 1]
    if black[a]:
        ans -= 1 - k
    else:
        ans += 1 - k
    black[a] ^= 1
    out.append(ans)
print("\n".join(map(str, out)))
