N = int(input())
for p in (2, 3):
    while N % p == 0:
        N //= p
print("Yes" if N == 1 else "No")
