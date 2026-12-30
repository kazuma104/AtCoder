import sys

data = list(map(int, sys.stdin.buffer.read().split()))
K, M = data[0], data[1]
D = 10007 * M
n = 0
for i in range(2, 2 + 2 * K, 2):
    c, l = data[i], data[i + 1]
    p = pow(10, l, 9 * D)
    n = (n * p + c * ((p - 1) // 9)) % D
print(n // M)
