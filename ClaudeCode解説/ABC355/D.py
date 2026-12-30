import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N = data[0]
L = sorted(data[1::2])
R = sorted(data[2::2])
apart = 0
k = 0  # l より小さい r の個数
for l in L:
    while k < N and R[k] < l:
        k += 1
    apart += k
print(N * (N - 1) // 2 - apart)
