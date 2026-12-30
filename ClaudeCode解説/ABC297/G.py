N, L, R = map(int, input().split())
x = 0
for a in map(int, input().split()):
    x ^= a % (L + R) // L
print("First" if x else "Second")
