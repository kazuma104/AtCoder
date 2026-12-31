N = int(input())
total = 0
for _ in range(N):
    x, u = input().split()
    if u == "JPY":
        total += float(x)
    else:
        total += float(x) * 380000
print(total)
