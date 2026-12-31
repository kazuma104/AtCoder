import numpy as np

N, P = map(int, input().split())
join = np.zeros(N + 2, dtype=np.int64)
split = np.zeros(N + 2, dtype=np.int64)
join[0] = 1
split[1] = 1
for _ in range(N - 1):
    new_join = join + split
    new_join[1:] += 3 * join[:-1]
    new_split = np.zeros_like(split)
    new_split[1:] += split[:-1]
    new_split[2:] += 2 * join[:-2]
    join = new_join % P
    split = new_split % P
print(*join[1:N].tolist())
