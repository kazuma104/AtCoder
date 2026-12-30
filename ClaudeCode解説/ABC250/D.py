N = int(input())
MAX = 10**6
prime = bytearray([1]) * (MAX + 1)
prime[0] = prime[1] = 0
for p in range(2, 1001):
    if prime[p]:
        prime[p * p::p] = bytes(len(range(p * p, MAX + 1, p)))
count = [0] * (MAX + 1)  # count[x] = x 以下の素数の個数
for x in range(1, MAX + 1):
    count[x] = count[x - 1] + prime[x]

ans = 0
for q in range(3, MAX + 1):
    if q**3 * 2 > N:
        break
    if prime[q]:
        ans += count[min(q - 1, N // q**3)]
print(ans)
