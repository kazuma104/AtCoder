import numpy as np

N, P = map(int, input().split())
primes = [p for p in range(2, P + 1) if all(p % q for q in range(2, p))]
lists = [np.array([1], dtype=np.int64), np.array([1], dtype=np.int64)]
for p in reversed(primes):
    k = 0 if len(lists[0]) <= len(lists[1]) else 1
    parts = [lists[k]]
    while True:  # p を 1 個、2 個、… と掛ける
        last = parts[-1]
        last = last[last <= N // p] * p
        if len(last) == 0:
            break
        parts.append(last)
    lists[k] = np.concatenate(parts)
a, b = lists
b.sort()
a.sort()
print(int(np.searchsorted(b, N // a, side="right").sum()))
