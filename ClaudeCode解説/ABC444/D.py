N = int(input())
A = list(map(int, input().split()))
top = max(A)
count = [0] * (top + 1)
for a in A:
    count[a - 1] += 1
for j in range(top - 1, -1, -1):  # count[j] = A が j より大きいものの個数
    count[j] += count[j + 1]
digits = []
carry = 0
for j in range(top):
    carry += count[j]
    digits.append(str(carry % 10))
    carry //= 10
if carry:
    digits.append(str(carry)[::-1])
print("".join(reversed(digits)))
