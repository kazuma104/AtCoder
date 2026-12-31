import sys
input = sys.stdin.readline

N = int(input())
A = [int(input()) for _ in range(N)]
ordered = sorted(A)
first, second = ordered[-1], ordered[-2]
for a in A:
    print(second if a == first else first)
