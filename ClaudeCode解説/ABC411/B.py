from itertools import accumulate

N = int(input())
D = list(map(int, input().split()))
for i in range(N - 1):
    print(*accumulate(D[i:]))
