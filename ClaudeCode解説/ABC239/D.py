def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n**0.5) + 1))


A, B, C, D = map(int, input().split())
win = any(all(not is_prime(x + y) for y in range(C, D + 1)) for x in range(A, B + 1))
print("Takahashi" if win else "Aoki")
