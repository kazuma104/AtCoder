N = int(input())
C = list(map(int, input().split()))
order = sorted((c, i) for i, c in enumerate(C, 1))
basis = []
total = 0
for c, x in order:
    for b in basis:
        x = min(x, x ^ b)
    if x > 0:  # 今までのものでは作れない
        basis.append(x)
        basis.sort(reverse=True)
        total += c
        if len(basis) == N:
            break
print(total)
