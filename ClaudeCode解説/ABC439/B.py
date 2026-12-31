N = int(input())
seen = set()
while N != 1 and N not in seen:
    seen.add(N)
    N = sum(int(c) ** 2 for c in str(N))
print("Yes" if N == 1 else "No")
