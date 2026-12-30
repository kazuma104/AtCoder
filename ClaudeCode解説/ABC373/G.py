from functools import cmp_to_key

N = int(input())
points = [tuple(map(int, input().split())) + (i // N, i % N) for i in range(2 * N)]
R = [0] * N
stack = [points]
while stack:
    rest = stack.pop()
    if not rest:
        continue
    s = min(rest, key=lambda p: (p[1], p[0]))
    x, y = s[0], s[1]
    others = [p for p in rest if p is not s]

    def compare(p, q):  # 外積がプラスなら、p の方が先
        cross = (p[0] - x) * (q[1] - y) - (p[1] - y) * (q[0] - x)
        return -1 if cross > 0 else 1

    others.sort(key=cmp_to_key(compare))
    balance = 1
    for i, t in enumerate(others):
        balance += 1 if t[2] == s[2] else -1
        if balance == 0:
            break
    if s[2] == 0:
        R[s[3]] = t[3] + 1
    else:
        R[t[3]] = s[3] + 1
    stack.append(others[:i])
    stack.append(others[i + 1:])
print(*R)
