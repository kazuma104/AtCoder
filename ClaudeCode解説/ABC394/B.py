N = int(input())
print("".join(sorted([input() for _ in range(N)], key=len)))
