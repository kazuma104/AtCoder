from collections import Counter

N = int(input())
A = Counter(map(int, input().split()))
B = list(map(int, input().split()))
C = list(map(int, input().split()))
print(sum(A[B[c - 1]] for c in C))
