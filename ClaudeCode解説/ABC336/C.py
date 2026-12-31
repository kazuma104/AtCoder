N = int(input()) - 1
if N == 0:
    print(0)
else:
    digits = []
    while N > 0:
        digits.append(str(N % 5 * 2))
        N //= 5
    print("".join(reversed(digits)))
