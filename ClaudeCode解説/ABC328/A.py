N, X = map(int, input().split())
print(sum(s for s in map(int, input().split()) if s <= X))
