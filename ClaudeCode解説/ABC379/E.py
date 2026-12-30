from itertools import accumulate

N = int(input())
S = input()
prefix = list(accumulate(i * int(d) for i, d in enumerate(S, 1)))
digits = []
carry = 0
for x in reversed(prefix):  # 10^0 の位から
    carry += x
    digits.append(str(carry % 10))
    carry //= 10
while carry:
    digits.append(str(carry % 10))
    carry //= 10
print("".join(reversed(digits)))
