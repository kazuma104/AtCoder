import numpy as np

N = int(input())
A = np.sort(np.array(input().split(), dtype=np.int64))
need = N - N // 2
LOG = 30

# 段 b ごとに、下 b ビットを除いた値の種類、始まりの場所、個数を用意する
levels = []
for b in range(LOG + 1):
    values = A >> b
    start = np.flatnonzero(np.r_[True, values[1:] != values[:-1]])
    levels.append((values[start], start, np.diff(np.r_[start, 2 * N])))


def enough(X, low):  # X の下 low ビットは 0
    k = X.bit_length() - 1
    top, start, size = levels[k + 1]
    g = int(size.argmax())  # 一番大きいグループ
    big = int(size[g])
    rest = 2 * N - big
    if big <= N:
        return True
    left, right = int(start[g]), int(start[g]) + big
    f = None
    for b in range(low, k + 1):
        value, begin, count = levels[b]
        l, r = np.searchsorted(begin, (left, right))
        value, count, begin = value[l:r], count[l:r], begin[l:r]
        # 相手の番号を探す
        partner = value ^ (X >> b)
        index = np.minimum(np.searchsorted(value, partner), len(value) - 1)
        other = np.where(value[index] == partner, count[index], 0)
        if f is None:
            f = np.minimum(count, other)
        else:
            # 1 つ下の段の子から計算する
            first = np.searchsorted(child_begin, begin)
            if X >> (b - 1) & 1:
                f = np.add.reduceat(f, first)
            else:
                bit = child_value & 1
                both = child_count + child_other
                zeros = np.add.reduceat(np.where(bit == 0, child_count, 0), first)
                f0 = np.add.reduceat(np.where(bit == 0, f, 0), first)
                f1 = np.add.reduceat(np.where(bit == 1, f, 0), first)
                # 相手の 0 の子の個数
                zeros_other = np.where(value[index] == partner, zeros[index], 0)
                case0 = zeros + zeros_other + f1
                case1 = count + other - zeros - zeros_other + f0
                f = np.minimum(np.minimum(count, other), np.minimum(case0, case1))
        child_value, child_begin, child_count, child_other = value, begin, count, other
    inside = int(f.sum()) // 2  # p と相手の両方から数えている
    return min(N, inside + rest) >= need


ans = 0
for k in range(LOG - 1, -1, -1):
    if enough(ans | 1 << k, k):
        ans |= 1 << k
print(ans)
