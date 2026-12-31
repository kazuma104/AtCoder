X, Y, Z, K = map(int, input().split())
A = sorted(map(int, input().split()), reverse=True)
B = sorted(map(int, input().split()), reverse=True)
C = sorted(map(int, input().split()), reverse=True)

sums = []
for i, a in enumerate(A, start=1):
    for j, b in enumerate(B, start=1):
        if i * j > K:
            break
        for k, c in enumerate(C, start=1):
            if i * j * k > K:
                break
            sums.append(a + b + c)
sums.sort(reverse=True)
print("\n".join(map(str, sums[:K])))
