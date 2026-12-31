N, X = map(int, input().split())
places = {0}
for _ in range(N):
    a, b = map(int, input().split())
    places = {p + a for p in places} | {p + b for p in places}
print("Yes" if X in places else "No")
