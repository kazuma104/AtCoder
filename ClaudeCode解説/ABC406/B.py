N, K = map(int, input().split())
x = 1
for a in map(int, input().split()):
    x *= a
    if x >= 10 ** K:
        x = 1
print(x)
