N, Q = map(int, input().split())
teeth = [1] * (N + 1)
for t in map(int, input().split()):
    teeth[t] = 1 - teeth[t]
print(sum(teeth[1:]))
