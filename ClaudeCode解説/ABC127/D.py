import sys
input = sys.stdin.readline

N, M = map(int, input().split())
cards = [(int(a), 1) for a in input().split()]
for _ in range(M):
    B, C = map(int, input().split())
    cards.append((C, B))
cards.sort(reverse=True)

total = 0
rest = N  # あと何枚選ぶか
for value, count in cards:
    use = min(count, rest)
    total += value * use
    rest -= use
print(total)
