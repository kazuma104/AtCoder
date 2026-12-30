N = int(input())
P = list(map(int, input().split()))
count = [0] * N
for i, p in enumerate(P):
    count[(i - p) % N] += 1  # 行くべき場所から進んでいる数
now = sum(c * min(s, N - s) for s, c in enumerate(count))
total = [0]
for c in count + count:
    total.append(total[-1] + c)

best = now
up = N // 2  # s が 0 〜 up-1 なら +1
down = (N + 1) // 2  # s が down 〜 N-1 なら -1
for r in range(N):
    # r 回回した後の s は、最初の s が (s - r) だったもの
    a = total[N - r + up] - total[N - r]
    b = total[N - r + N] - total[N - r + down]
    now += a - b
    best = min(best, now)
print(best)
