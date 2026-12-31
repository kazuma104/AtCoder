N = int(input())
R = []
for i in range(1, N + 1):
    S, P = input().split()
    R.append((S, -int(P), i))
R.sort()
for S, P, i in R:
    print(i)
