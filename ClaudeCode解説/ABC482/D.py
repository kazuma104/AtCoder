N = int(input())
X = list(map(int, input().split()))
for k in range(N):
    left, right = X[k] - X[0], X[-1] - X[k]
    if left == 0 or right == 0:
        print((left + right) // 2)
        continue
    a, b = X[k] - X[k - 1], X[k + 1] - X[k]
    print(min(max(left, right + a), max(right, left + b)) // 2)
