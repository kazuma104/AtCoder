N = int(input())
A = list(map(int, input().split()))
M = int(input())
mochi = set(map(int, input().split()))
X = int(input())
can = [False] * (X + 1)
can[0] = True
for i in range(1, X + 1):
    if i not in mochi:
        can[i] = any(i >= a and can[i - a] for a in A)
print("Yes" if can[X] else "No")
