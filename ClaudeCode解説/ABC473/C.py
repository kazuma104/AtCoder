N, K = map(int, input().split())
count = [0] * K
for a in map(int, input().split()):
    count[a - 1] += 1
m = max(count)
print(sum(c >= m - 1 for c in count))
