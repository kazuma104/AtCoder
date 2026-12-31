import sys
input = sys.stdin.readline

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]

parity = (points[0][0] + points[0][1]) % 2
if any((x + y) % 2 != parity for x, y in points):
    print(-1)
else:
    arms = [1 << k for k in range(30, -1, -1)]  # 長い順
    if parity == 0:
        arms.append(1)
    print(len(arms))
    print(*arms)
    for x, y in points:
        mode = ""
        for d in arms:
            if abs(x) >= abs(y):  # 残りの大きい方を減らす
                if x >= 0:
                    mode += "R"
                    x -= d
                else:
                    mode += "L"
                    x += d
            else:
                if y >= 0:
                    mode += "U"
                    y -= d
                else:
                    mode += "D"
                    y += d
        print(mode)
