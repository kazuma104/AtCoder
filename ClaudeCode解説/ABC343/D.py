import sys
input = sys.stdin.readline

N, T = map(int, input().split())
score = [0] * (N + 1)
count = {0: N}
out = []
for _ in range(T):
    a, b = map(int, input().split())
    old = score[a]
    count[old] -= 1
    if count[old] == 0:
        del count[old]
    score[a] = old + b
    count[old + b] = count.get(old + b, 0) + 1
    out.append(len(count))
print("\n".join(map(str, out)))
