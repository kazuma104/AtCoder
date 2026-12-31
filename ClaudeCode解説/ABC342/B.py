N = int(input())
P = list(map(int, input().split()))
pos = {p: i for i, p in enumerate(P)}
for _ in range(int(input())):
    a, b = map(int, input().split())
    print(a if pos[a] < pos[b] else b)
