A, B = map(int, input().split())
total = 0
for _ in range(2):
    if A >= B:
        total += A
        A -= 1
    else:
        total += B
        B -= 1
print(total)
