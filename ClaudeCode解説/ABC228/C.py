import sys
input = sys.stdin.readline

N, K = map(int, input().split())
P = [sum(map(int, input().split())) for _ in range(N)]
border = sorted(P, reverse=True)[K - 1]
for p in P:
    print("Yes" if p + 300 >= border else "No")
