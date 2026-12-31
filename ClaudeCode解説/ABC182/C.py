from itertools import combinations

digits = [int(c) for c in input()]
total = sum(digits)
answer = -1
for k in range(min(3, len(digits))):  # 消す桁数は 2 以下で足りる
    if any((total - sum(c)) % 3 == 0 for c in combinations(digits, k)):
        answer = k
        break
print(answer)
