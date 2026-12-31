from collections import Counter

N = int(input())
A = input().split()
print(sum(c * (c - 1) // 2 * (N - c) for c in Counter(A).values()))
