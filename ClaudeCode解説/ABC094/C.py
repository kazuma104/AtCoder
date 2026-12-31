N = int(input())
X = list(map(int, input().split()))

ordered = sorted(X)
L = ordered[N // 2 - 1]
R = ordered[N // 2]
for x in X:
    print(R if x <= L else L)
