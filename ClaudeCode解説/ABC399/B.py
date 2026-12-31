N = int(input())
P = list(map(int, input().split()))
for p in P:
    print(sum(q > p for q in P) + 1)
