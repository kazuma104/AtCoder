import sys
input = sys.stdin.readline

N = int(input())
parent = {}


def find(x):
    parent.setdefault(x, x)
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


ok = True
for _ in range(N):
    s, t = input().split()
    a, b = find(s), find(t)
    if a == b:
        ok = False
    parent[a] = b
print("Yes" if ok else "No")
