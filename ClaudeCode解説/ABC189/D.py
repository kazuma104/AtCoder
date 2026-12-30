N = int(input())
t = f = 1  # x_0 だけのとき
for _ in range(N):
    total = 2 * (t + f)
    if input() == "OR":
        t = 2 * t + f
    f = total - t
print(t)
