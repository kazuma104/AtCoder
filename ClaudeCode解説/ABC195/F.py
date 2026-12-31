A, B = map(int, input().split())
primes = [p for p in range(2, 73) if all(p % q for q in range(2, p))]

dp = {0: 1}
for x in range(A, B + 1):
    mask = 0
    for i, p in enumerate(primes):
        if x % p == 0:
            mask |= 1 << i
    new = dict(dp)  # x を選ばない
    for used, ways in dp.items():
        if used & mask == 0:
            new[used | mask] = new.get(used | mask, 0) + ways
    dp = new
print(sum(dp.values()))
