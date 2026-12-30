N = int(input())
A = list(map(int, input().split()))

tree = [0] * (N + 1)
inversions = 0
for i, a in enumerate(A):
    smaller = 0  # 今までに出た、a より小さい数の個数
    x = a
    while x > 0:
        smaller += tree[x]
        x -= x & -x
    inversions += i - smaller
    x = a + 1
    while x <= N:
        tree[x] += 1
        x += x & -x

for a in A:
    print(inversions)
    inversions += (N - 1 - a) - a
