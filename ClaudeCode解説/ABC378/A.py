A = input().split()
print(sum(A.count(c) // 2 for c in set(A)))
