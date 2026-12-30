import sys
input = sys.stdin.readline

LIMIT = 10**5
is_prime = [True] * (LIMIT + 1)
is_prime[0] = is_prime[1] = False
for p in range(2, int(LIMIT**0.5) + 1):
    if is_prime[p]:
        for multiple in range(p * p, LIMIT + 1, p):
            is_prime[multiple] = False

# count[x] = x 以下の、2017に似た数の個数
count = [0] * (LIMIT + 1)
for x in range(1, LIMIT + 1):
    like = x % 2 == 1 and is_prime[x] and is_prime[(x + 1) // 2]
    count[x] = count[x - 1] + like

Q = int(input())
for _ in range(Q):
    l, r = map(int, input().split())
    print(count[r] - count[l - 1])
