N = int(input())
A = sorted(map(int, input().split()), reverse=True)

pairs = []
i = 0
while i < N - 1 and len(pairs) < 2:
    if A[i] == A[i + 1]:
        pairs.append(A[i])
        i += 2
    else:
        i += 1
print(pairs[0] * pairs[1] if len(pairs) == 2 else 0)
