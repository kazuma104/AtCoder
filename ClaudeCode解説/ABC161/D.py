K = int(input())
numbers = list(range(1, 10))
i = 0
while len(numbers) < K:
    x = numbers[i]
    i += 1
    d = x % 10
    for e in (d - 1, d, d + 1):
        if 0 <= e <= 9:
            numbers.append(10 * x + e)
print(numbers[K - 1])
