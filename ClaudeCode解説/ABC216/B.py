N = int(input())
print("Yes" if len({input() for _ in range(N)}) < N else "No")
