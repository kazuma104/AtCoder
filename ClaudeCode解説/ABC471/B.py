N = int(input())
S = [input().lower() for _ in range(N)]
print(max(S.count(s) for s in S))
