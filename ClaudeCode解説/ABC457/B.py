import sys

L = sys.stdin.read().split("\n")
N = int(L[0])
X, Y = map(int, L[N + 1].split())
print(L[X].split()[Y])
