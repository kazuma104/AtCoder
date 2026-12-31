N, M = map(int, input().split())
sets = []
for _ in range(M):
    input()
    sets.append(sum(1 << (int(a) - 1) for a in input().split()))
ans = 0
for choice in range(1 << M):
    union = 0
    for i in range(M):
        if choice >> i & 1:
            union |= sets[i]
    if union == (1 << N) - 1:
        ans += 1
print(ans)
