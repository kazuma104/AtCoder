N = int(input())
x = y = 0
for _ in range(N):
    a, b = map(int, input().split())
    x += a
    y += b
if x > y:
    print("Takahashi")
elif x < y:
    print("Aoki")
else:
    print("Draw")
