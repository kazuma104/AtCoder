numbers = []
for s in range(1, 1 << 10):
    x = 0
    for d in range(9, -1, -1):
        if s >> d & 1:
            x = x * 10 + d
    if x > 0:
        numbers.append(x)
numbers.sort()
print(numbers[int(input()) - 1])
