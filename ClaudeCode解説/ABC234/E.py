X = int(input())
best = 10**20
for first in range(1, 10):
    for diff in range(-9, 10):
        number = 0
        digit = first
        for _ in range(18):
            number = number * 10 + digit
            if number >= X:
                best = min(best, number)
            digit += diff
            if not 0 <= digit <= 9:
                break
print(best)
