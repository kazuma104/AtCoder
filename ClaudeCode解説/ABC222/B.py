N, P = map(int, input().split())
print(sum(a < P for a in map(int, input().split())))
