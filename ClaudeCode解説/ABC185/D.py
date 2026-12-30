N, M = map(int, input().split())
A = [0] + sorted(map(int, input().split())) + [N + 1] if M else [0, N + 1]
gaps = [b - a - 1 for a, b in zip(A, A[1:]) if b - a > 1]
if gaps:
    k = min(gaps)
    print(sum((g + k - 1) // k for g in gaps))
else:
    print(0)
