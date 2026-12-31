import sys
input = sys.stdin.readline

count = [0] * (10**6 + 1)
kinds = 0
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        count[q[1]] += 1
        if count[q[1]] == 1:
            kinds += 1
    elif q[0] == 2:
        count[q[1]] -= 1
        if count[q[1]] == 0:
            kinds -= 1
    else:
        print(kinds)
