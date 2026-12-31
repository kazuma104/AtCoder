N = int(input())
A = list(map(int, input().split()))
print(sum(a for a in set(A) if A.count(a) % 2 == 1))
