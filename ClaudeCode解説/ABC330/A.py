N, L = map(int, input().split())
print(sum(a >= L for a in map(int, input().split())))
