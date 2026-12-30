N, A, B = map(int, input().split())
W = A + B
D = sorted({int(d) % W for d in input().split()})
D.append(D[0] + W)
print("Yes" if any(y - x - 1 >= B for x, y in zip(D, D[1:])) else "No")
