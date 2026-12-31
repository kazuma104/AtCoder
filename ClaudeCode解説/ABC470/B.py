N = int(input())
C = input().split()
print(N - max(C.count(c) for c in C))
