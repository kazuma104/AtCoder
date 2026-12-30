N = int(input())
P = list(map(int, input().split()))
left = [-1] * N  # 左の範囲の、一番高い塔
right = [-1] * N
stack = []
for i in range(N):
    last = -1
    while stack and P[stack[-1]] < P[i]:
        last = stack.pop()
    left[i] = last
    if stack:
        right[stack[-1]] = i
    stack.append(i)
place = [0] * (N + 1)
for i in range(N):
    place[P[i]] = i
f = [0] * N
for h in range(1, N + 1):
    i = place[h]
    for j in (left[i], right[i]):
        if j >= 0:
            f[i] = max(f[i], abs(i - j) + f[j])
print(f[place[N]])
