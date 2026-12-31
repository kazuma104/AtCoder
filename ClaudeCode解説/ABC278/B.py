H, M = map(int, input().split())
while True:
    A, B = divmod(H, 10)
    C, D = divmod(M, 10)
    if A * 10 + C <= 23 and B * 10 + D <= 59:
        break
    M += 1
    if M == 60:
        M = 0
        H = (H + 1) % 24
print(H, M)
