N, T = map(int, input().split())
A = list(map(int, input().split()))
T %= sum(A)
for i, a in enumerate(A, 1):
    if T < a:
        print(i, T)
        break
    T -= a
