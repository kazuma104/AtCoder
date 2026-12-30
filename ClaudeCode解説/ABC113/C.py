import sys
input = sys.stdin.readline

N, M = map(int, input().split())
cities = []
for i in range(M):
    p, y = map(int, input().split())
    cities.append((y, p, i))

count = [0] * (N + 1)
ans = [""] * M
for y, p, i in sorted(cities):
    count[p] += 1
    ans[i] = f"{p:06d}{count[p]:06d}"
print("\n".join(ans))
