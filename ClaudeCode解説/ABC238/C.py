N = int(input())
total = 0
start = 1  # d 桁の最初の数
while start <= N:
    last = min(N, start * 10 - 1)
    n = last - start + 1
    total += n * (n + 1) // 2
    start *= 10
print(total % 998244353)
