A = list(map(int, input().split()))
print("Yes" if max(A) * 2 == sum(A) else "No")
