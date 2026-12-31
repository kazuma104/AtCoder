import sys
input = sys.stdin.readline

N = int(input())
cards = []
for i in range(1, N + 1):
    a, c = map(int, input().split())
    cards.append((a, c, i))
cards.sort(reverse=True)
low = 10**10
ans = []
for a, c, i in cards:
    if c < low:
        low = c
        ans.append(i)
ans.sort()
print(len(ans))
print(*ans)
