import sys
input = sys.stdin.readline

N = int(input())
A = [0] + list(map(int, input().split())) + [-1]
after = {}
before = {}
for a, b in zip(A, A[1:]):
    after[a] = b
    before[b] = a
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        x, y = q[1], q[2]
        z = after[x]
        after[x] = y
        after[y] = z
        before[y] = x
        before[z] = y
    else:
        x = q[1]
        p, z = before[x], after[x]
        after[p] = z
        before[z] = p
ans = []
x = after[0]
while x != -1:
    ans.append(x)
    x = after[x]
print(*ans)
