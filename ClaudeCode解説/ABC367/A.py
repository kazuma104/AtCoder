A, B, C = map(int, input().split())
awake = True
t = B
while t != C:
    if t == A:
        awake = False
    t = (t + 1) % 24
print("Yes" if awake else "No")
