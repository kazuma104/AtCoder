N = int(input())
S = input()
C = list(map(int, input().split()))
a = [0]
b = [0]
for i in range(N):
    same = int(S[i]) == i % 2  # 0101… の形と合っているか
    a.append(a[-1] + (0 if same else C[i]))
    b.append(b[-1] + (C[i] if same else 0))
print(min(min(a[p] + b[N] - b[p], b[p] + a[N] - a[p]) for p in range(1, N)))
