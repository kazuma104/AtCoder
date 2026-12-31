A, B, C, K = map(int, input().split())
S, T = map(int, input().split())
price = A * S + B * T
if S + T >= K:
    price -= C * (S + T)
print(price)
