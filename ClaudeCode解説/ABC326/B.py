N = int(input())
while (N // 100) * (N // 10 % 10) != N % 10:
    N += 1
print(N)
