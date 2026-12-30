import sys
input = sys.stdin.readline

N = int(input())
gap = 0
effects = []
for _ in range(N):
    a, b = map(int, input().split())
    gap += a
    effects.append(2 * a + b)
effects.sort(reverse=True)

count = 0
for e in effects:
    gap -= e
    count += 1
    if gap < 0:
        break
print(count)
