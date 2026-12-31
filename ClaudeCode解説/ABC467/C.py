N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split())) + [0]
x = 0
different = 0
for a, b in zip(A, B):
    different += a ^ x
    x ^= b
print(min(different, N - different))
