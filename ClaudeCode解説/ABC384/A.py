N, a, b = input().split()
print("".join(c if c == a else b for c in input()))
