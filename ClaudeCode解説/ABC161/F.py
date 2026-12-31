def divisors(n):
    result = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            result.append(i)
            if i * i != n:
                result.append(n // i)
        i += 1
    return result


N = int(input())
count = len(divisors(N - 1)) - 1  # 1 を除く
for k in divisors(N):
    if k == 1:
        continue
    n = N
    while n % k == 0:
        n //= k
    if n % k == 1:
        count += 1
print(count)
