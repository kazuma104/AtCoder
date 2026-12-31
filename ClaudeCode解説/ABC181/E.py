from bisect import bisect_left

N, M = map(int, input().split())
H = sorted(map(int, input().split()))
W = list(map(int, input().split()))

# front[k] = 前の 2k 人を隣同士で組んだ差の合計
front = [0]
for i in range(0, N - 1, 2):
    front.append(front[-1] + H[i + 1] - H[i])
# back[k] = 番号 2k の児童より後ろを、隣同士で組んだ差の合計
back = [0]
for i in range(N - 1, 0, -2):
    back.append(back[-1] + H[i] - H[i - 1])
back.reverse()

best = float("inf")
for w in W:
    k = bisect_left(H, w) // 2  # 先生は番号 2k の児童と組む
    best = min(best, front[k] + abs(H[2 * k] - w) + back[k])
print(best)
