N, X = map(int, input().split())
A = set(map(int, input().split()))
print("Yes" if any(a + X in A for a in A) else "No")
