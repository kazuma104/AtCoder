A, B = map(int, input().split())
print("Nine" if 9 in (A + B, A - B, A * B) or A == 9 * B else "Nein")
