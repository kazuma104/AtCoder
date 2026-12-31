N = int(input())
A = set(map(int, input().split()))
for x in range(min(A), max(A) + 1):
    if x not in A:
        print(x)
