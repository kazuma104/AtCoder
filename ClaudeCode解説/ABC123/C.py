N = int(input())
smallest = min(int(input()) for _ in range(5))
print((N + smallest - 1) // smallest + 4)
