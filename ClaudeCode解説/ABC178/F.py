N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

count_a = [0] * (N + 1)
count_b = [0] * (N + 1)
for a in A:
    count_a[a] += 1
for b in B:
    count_b[b] += 1

if any(x + y > N for x, y in zip(count_a, count_b)):
    print("No")
else:
    shift = 0
    until_a = 0  # A の v 以下の個数
    below_b = 0  # B の v より小さい数の個数
    for v in range(1, N + 1):
        until_a += count_a[v]
        shift = max(shift, until_a - below_b)
        below_b += count_b[v]
    shift %= N
    print("Yes")
    print(*(B[N - shift:] + B[:N - shift]))
