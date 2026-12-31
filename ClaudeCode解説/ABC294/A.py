N = int(input())
print(*[a for a in map(int, input().split()) if a % 2 == 0])
