N, K = map(int, input().split())
total = N
t = 0
while total < K:
    t += 1
    total += N + t
print(t)
