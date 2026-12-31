import sys
input = sys.stdin.readline

N, C = map(int, input().split())
T = 10**5 + 1
# used[c][x] = 1 なら、チャンネル c が (x-1, x] の枠を使う
used = [bytearray(T) for _ in range(C)]
for _ in range(N):
    s, t, c = map(int, input().split())
    for x in range(s, t + 1):  # 開始直前の枠 s も使う
        used[c - 1][x] = 1

# 枠ごとに、使っているチャンネル数を合計する
print(max(map(sum, zip(*used))))
