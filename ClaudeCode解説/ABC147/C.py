N = int(input())
statements = []
for _ in range(N):
    A = int(input())
    statements.append([tuple(map(int, input().split())) for _ in range(A)])

best = 0
for state in range(1 << N):
    ok = True
    for i in range(N):
        if state >> i & 1:  # 人 i は正直者
            for x, y in statements[i]:
                if (state >> (x - 1) & 1) != y:
                    ok = False
    if ok:
        best = max(best, bin(state).count("1"))
print(best)
