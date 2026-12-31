N, M = map(int, input().split())
A = list(map(int, input().split()))
count = [0] * (N + 1)
winner = 0
for a in A:
    count[a] += 1
    if count[a] > count[winner] or (count[a] == count[winner] and a < winner):
        winner = a
    print(winner)
