numbers = list(map(int, input().split()))
X = max(numbers)
if (3 * X - sum(numbers)) % 2 == 1:
    X += 1
print((3 * X - sum(numbers)) // 2)
