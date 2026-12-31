N, M = map(int, input().split())
A = list(map(int, input().split()))
s = sum(A)
print("Yes" if sum(a * 4 * M >= s for a in A) >= M else "No")
