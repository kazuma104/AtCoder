A, B = input().split()
hard = any(int(a) + int(b) >= 10 for a, b in zip(A[::-1], B[::-1]))
print("Hard" if hard else "Easy")
