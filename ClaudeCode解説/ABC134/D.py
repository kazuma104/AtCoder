N = int(input())
a = [0] + list(map(int, input().split()))

ball = [0] * (N + 1)
for i in range(N, 0, -1):
    others = sum(ball[2 * i::i])  # 2i, 3i, ... の箱の合計
    ball[i] = (others + a[i]) % 2

boxes = [i for i in range(1, N + 1) if ball[i] == 1]
print(len(boxes))
print(*boxes)
