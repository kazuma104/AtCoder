N = int(input())
print(sum(max(0, a - 10) for a in map(int, input().split())))
