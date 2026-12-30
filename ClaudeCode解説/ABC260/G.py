import sys
import numpy as np

data = sys.stdin.buffer.read().split()
N, M = int(data[0]), int(data[1])
S = [(np.frombuffer(s, dtype=np.uint8) == ord("O")).astype(np.int32) for s in data[2:2 + N]]
answer = np.zeros((N, N), dtype=np.int32)
left = np.zeros(N, dtype=np.int32)
right = np.zeros(N + 2 * M, dtype=np.int32)
for i in range(N):
    right[:-2] = right[2:].copy()  # 2 つ左にずらす
    right[-2:] = 0
    left += S[i]
    right[2 * M:] += S[i]
    if i >= M:  # 三角形が終わったコマ
        left -= S[i - M]
        right[:N] -= S[i - M]
    answer[i] = np.cumsum(left - right[:N])
queries = np.array(data[3 + N:], dtype=np.int64).reshape(-1, 2) - 1
print("\n".join(map(str, answer[queries[:, 0], queries[:, 1]].tolist())))
