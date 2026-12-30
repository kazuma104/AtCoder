N, S, T, A, B = map(int, input().split())


def cost(k):
    return B * N / k + A * (k - 1) / 2


best = A * (T - S) if S <= T else float("inf")
middle = int((2 * B * N / A)**0.5)
for k in range(middle - 2, middle + 3):
    k = max(1, min(T, k))
    best = min(best, cost(k))
print(best)
