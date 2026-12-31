N = int(input())
P = list(map(int, input().split()))
print(max(0, max(P[1:]) + 1 - P[0]))
