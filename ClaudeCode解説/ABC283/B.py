import sys

input = sys.stdin.readline
N = int(input())
A = [0] + input().split()
for _ in range(int(input())):
    q = input().split()
    k = int(q[1])
    if q[0] == "1":
        A[k] = q[2]
    else:
        print(A[k])
