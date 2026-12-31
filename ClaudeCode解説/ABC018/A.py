P = [int(input()) for _ in range(3)]
for a in P:
    print(sum(b > a for b in P) + 1)
