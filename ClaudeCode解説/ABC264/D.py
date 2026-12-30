S = input()
A = ["atcoder".index(c) for c in S]
print(sum(A[i] > A[j] for i in range(7) for j in range(i + 1, 7)))
