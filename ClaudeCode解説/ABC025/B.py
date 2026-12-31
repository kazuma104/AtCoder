N, A, B = map(int, input().split())
x = 0
for _ in range(N):
    s, d = input().split()
    d = min(max(int(d), A), B)
    if s == "East":
        x += d
    else:
        x -= d
if x > 0:
    print("East", x)
elif x < 0:
    print("West", -x)
else:
    print(0)
