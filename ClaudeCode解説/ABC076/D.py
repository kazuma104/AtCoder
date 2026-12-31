N = int(input())
t = list(map(int, input().split()))
limit = list(map(int, input().split()))

total = sum(t) * 2  # 0.5 秒きざみの個数
v = [1000.0] * (total + 1)
v[0] = v[total] = 0.0

now = 0
for length, speed in zip(t, limit):
    end = now + length * 2
    for i in range(now, end + 1):  # 境目は両方の区間の小さい方になる
        v[i] = min(v[i], speed)
    now = end

for i in range(total):  # 加速の制限
    v[i + 1] = min(v[i + 1], v[i] + 0.5)
for i in range(total, 0, -1):  # 減速の制限
    v[i - 1] = min(v[i - 1], v[i] + 0.5)

# 台形の面積の合計
print(sum((v[i] + v[i + 1]) * 0.5 / 2 for i in range(total)))
