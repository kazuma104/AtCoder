T = [int(input()) for _ in range(5)]
up = [(t + 9) // 10 * 10 for t in T]
print(sum(up) - max(u - t for u, t in zip(up, T)))
