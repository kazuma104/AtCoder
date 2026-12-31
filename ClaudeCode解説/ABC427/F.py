import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))


def sums(items):  # (最後を選んでいない余りの一覧, 最後を選んだ余りの一覧)
    no = np.zeros(1, dtype=np.int64)
    yes = np.zeros(0, dtype=np.int64)
    for a in items:
        no, yes = np.concatenate((no, yes)), (no + a) % M
    return no, yes


def count(x, y):
    y = np.sort(y)
    want = np.sort((M - x) % M)
    return int((np.searchsorted(y, want, "right") - np.searchsorted(y, want, "left")).sum())


h = N // 2
l0, l1 = sums(A[:h])
r0, r1 = sums(A[h:][::-1])  # 逆から加えると、「最後」が後半の最初になる
print(count(l0, np.concatenate((r0, r1))) + count(l1, r0))
