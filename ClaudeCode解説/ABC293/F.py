def root(n, k):  # n の k 乗根（切り捨て）
    b = int(round(n ** (1 / k)))
    while b**k > n:
        b -= 1
    while (b + 1) ** k <= n:
        b += 1
    return b


for _ in range(int(input())):
    N = int(input())
    candidates = {N, N - 1}
    for k in range(2, 60):
        candidates.add(root(N, k))
    count = 0
    for b in candidates:
        if b < 2:
            continue
        x = N
        while x % b <= 1 and x > 0:
            x //= b
        if x == 0:
            count += 1
    print(count)
