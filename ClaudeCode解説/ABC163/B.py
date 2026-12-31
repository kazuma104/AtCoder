N, M = map(int, input().split())
rest = N - sum(map(int, input().split()))
print(rest if rest >= 0 else -1)
