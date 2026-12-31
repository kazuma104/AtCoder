N = int(input())

best = len(str(N))  # 1 × N のとき
a = 1
while a * a <= N:
    if N % a == 0:
        best = min(best, len(str(N // a)))
    a += 1
print(best)
