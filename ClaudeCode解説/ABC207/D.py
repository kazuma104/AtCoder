N = int(input())


def read():
    points = [tuple(map(int, input().split())) for _ in range(N)]
    sx = sum(x for x, y in points)
    sy = sum(y for x, y in points)
    return [(N * x - sx, N * y - sy) for x, y in points]  # 重心を原点に


def times(p, q):
    # 複素数の掛け算
    return (p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0])


S = read()
T = read()
if N == 1:
    print("Yes")
else:
    s = S[0] if S[0] != (0, 0) else S[1]
    target = {times(q, s) for q in T}
    answer = "No"
    for t in T:
        if t[0]**2 + t[1]**2 == s[0]**2 + s[1]**2:
            if {times(p, t) for p in S} == target:
                answer = "Yes"
                break
    print(answer)
