A = []
for _ in range(int(input())):
    t, x = map(int, input().split())
    if t == 1:
        A.append(x)
    else:
        print(A[-x])
