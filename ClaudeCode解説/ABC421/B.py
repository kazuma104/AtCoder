a, b = map(int, input().split())
for _ in range(8):
    a, b = b, int(str(a + b)[::-1])
print(b)
