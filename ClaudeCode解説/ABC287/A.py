N = int(input())
c = sum(input() == "For" for _ in range(N))
print("Yes" if c * 2 > N else "No")
