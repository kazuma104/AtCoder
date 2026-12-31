import sys
input = sys.stdin.readline

N, H = map(int, input().split())
swords = [tuple(map(int, input().split())) for _ in range(N)]

swing = max(a for a, b in swords)  # 振るときの最大ダメージ
throws = sorted((b for a, b in swords if b > swing), reverse=True)

count = 0
for b in throws:
    if H <= 0:
        break
    H -= b
    count += 1
if H > 0:
    count += (H + swing - 1) // swing  # 切り上げ
print(count)
