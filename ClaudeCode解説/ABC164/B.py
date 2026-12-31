A, B, C, D = map(int, input().split())
takahashi = (C + B - 1) // B
aoki = (A + D - 1) // D
print("Yes" if takahashi <= aoki else "No")
