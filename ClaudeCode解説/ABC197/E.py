import sys
input = sys.stdin.readline

N = int(input())
balls = {}
for _ in range(N):
    x, c = map(int, input().split())
    if c in balls:
        l, r = balls[c]
        balls[c] = (min(l, x), max(r, x))
    else:
        balls[c] = (x, x)

states = [(0, 0)]  # (今の場所, かかった時間)
for c in sorted(balls):
    l, r = balls[c]
    end_right = min(t + abs(p - l) for p, t in states) + r - l
    end_left = min(t + abs(p - r) for p, t in states) + r - l
    states = [(l, end_left), (r, end_right)]
print(min(t + abs(p) for p, t in states))
