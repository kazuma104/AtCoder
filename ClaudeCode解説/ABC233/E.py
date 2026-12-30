from itertools import accumulate

X = input()
sums = list(accumulate(map(int, X)))  # 上の桁からの合計
result = []
carry = 0
for s in reversed(sums):
    carry += s
    result.append(str(carry % 10))
    carry //= 10
while carry:
    result.append(str(carry % 10))
    carry //= 10
print("".join(reversed(result)))
