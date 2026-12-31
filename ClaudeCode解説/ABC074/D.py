import numpy as np

N = int(input())
A = np.array([list(map(int, input().split())) for _ in range(N)])

needed = ~np.eye(N, dtype=bool)  # 直通の道路が必要か（自分自身は不要）
ok = True
for k in range(N):
    through = A[:, k:k + 1] + A[k:k + 1, :]  # k を経由した距離
    if (through < A).any():  # もっと近い道がある
        ok = False
        break
    same = through == A
    same[k, :] = False  # k 自身が端のときは経由ではない
    same[:, k] = False
    needed &= ~same

print(int(A[needed].sum()) // 2 if ok else -1)
