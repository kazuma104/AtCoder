X, A, D, N = map(int, input().split())
if D < 0:  # 符号を反対にする
    X, A, D = -X, -A, -D
last = A + D * (N - 1)
if X <= A:
    print(A - X)
elif X >= last:
    print(X - last)
else:
    r = (X - A) % D
    print(min(r, D - r))
