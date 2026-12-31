N = int(input())


def is_prime(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


ans = []
x = 11
while len(ans) < N:
    if is_prime(x):
        ans.append(x)
    x += 5  # 5 で割って 1 余る数だけを調べる
print(*ans)
