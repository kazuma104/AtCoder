import sys
input = sys.stdin.readline

N, X = map(int, input().split())
FULL = (1 << 30) - 1
zero, one = 0, FULL
out = []
for _ in range(N):
    t, a = map(int, input().split())
    if t == 1:
        zero &= a
        one &= a
    elif t == 2:
        zero |= a
        one |= a
    else:
        zero ^= a
        one ^= a
    X = (X & one) | ((FULL ^ X) & zero)
    out.append(X)
print("\n".join(map(str, out)))
