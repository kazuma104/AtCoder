import sys
input = sys.stdin.readline

N = int(input())
number = {}  # (始まり, k) → 番号
out = []
k = 0
while 1 << k <= N:
    for l in range(1, N - (1 << k) + 2):
        number[l, k] = len(out) + 1
        out.append(f"{l} {l + (1 << k) - 1}")
    k += 1
print(len(out))
print("\n".join(out), flush=True)

for _ in range(int(input())):
    L, R = map(int, input().split())
    k = (R - L + 1).bit_length() - 1
    print(number[L, k], number[R - (1 << k) + 1, k], flush=True)
