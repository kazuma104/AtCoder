N, K = map(int, input().split())

one = 6 * (K - 1) * (N - K)  # K が1個
two = 3 * (N - 1)  # K が2個
three = 1  # K が3個
print((one + two + three) / N**3)
