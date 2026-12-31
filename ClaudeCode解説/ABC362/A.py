R, G, B = input().split()
C = input()
price = {"Red": int(R), "Green": int(G), "Blue": int(B)}
print(min(v for k, v in price.items() if k != C))
