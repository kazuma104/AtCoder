S = input()
N = len(S)
count = [0] * N

target = 0
for i in range(N - 1, -1, -1):  # 右から見る
    if S[i] == "L":
        target = i
    else:
        count[target - (target - i) % 2] += 1
for i in range(N):  # 左から見る
    if S[i] == "R":
        target = i
    else:
        count[target + (i - target) % 2] += 1
print(*count)
