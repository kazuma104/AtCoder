N = int(input())
A = list(map(int, input().split()))
S = input()


def mex(*values):
    m = 0
    while m in values:
        m += 1
    return m


table = [[[mex(a, e, b) for b in range(3)] for e in range(3)] for a in range(3)]
left = [0] * 3
right = [0] * 3
for a, c in zip(A, S):
    if c == "X":
        right[a] += 1
ans = 0
for e, c in zip(A, S):
    if c == "M":
        left[e] += 1
    elif c == "X":
        right[e] -= 1
    else:
        for a in range(3):
            for b in range(3):
                ans += left[a] * right[b] * table[a][e][b]
print(ans)
