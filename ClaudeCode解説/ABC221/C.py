from itertools import product

digits = sorted(input(), reverse=True)
best = 0
for choice in product([0, 1], repeat=len(digits)):
    numbers = ["0", "0"]  # 空にならないように 0 を付けておく
    for d, c in zip(digits, choice):
        numbers[c] += d
    best = max(best, int(numbers[0]) * int(numbers[1]))
print(best)
