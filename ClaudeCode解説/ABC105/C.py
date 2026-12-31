N = int(input())

if N == 0:
    print(0)
else:
    digits = []
    while N != 0:
        r = N % 2  # 負の数でも 0 か 1 になる
        digits.append(str(r))
        N = (N - r) // -2
    print("".join(reversed(digits)))
