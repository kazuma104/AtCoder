import sys
input = sys.stdin.readline

N = int(input())
S = list(input().strip())
flipped = False
for _ in range(int(input())):
    t, a, b = map(int, input().split())
    if t == 1:
        a -= 1
        b -= 1
        if flipped:
            a = (a + N) % (2 * N)
            b = (b + N) % (2 * N)
        S[a], S[b] = S[b], S[a]
    else:
        flipped = not flipped
if flipped:
    S = S[N:] + S[:N]
print("".join(S))
