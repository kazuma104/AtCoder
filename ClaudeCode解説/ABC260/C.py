N, X, Y = map(int, input().split())
red, blue = 1, 0
for _ in range(N - 1):
    blue += red * X  # 赤を変える
    red += blue  # 青を変えてできる赤と、赤からできた赤
    blue *= Y
print(blue)
