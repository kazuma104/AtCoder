import numpy as np

N, M = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
ans = 0
for d in range(1, 11):
    B = np.sort(A[(A >= 10 ** (d - 1)) & (A < 10**d)] % M)
    if len(B) == 0:
        continue
    want = np.sort(-(A % M * (10**d % M)) % M)
    ans += int((np.searchsorted(B, want, "right") - np.searchsorted(B, want, "left")).sum())
print(ans)
