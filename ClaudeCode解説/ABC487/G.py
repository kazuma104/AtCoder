import numpy as np


def main():
    N = int(input())
    A, B = zip(*[map(int, input().split()) for _ in range(N)])
    top = max(A) * sum(B)
    lcm = np.ones(1, dtype=np.int64)
    need = np.zeros(1, dtype=np.int64)
    sign = -np.ones(1, dtype=np.int64)
    for a, b in zip(A, B):
        x = a // np.gcd(lcm, a)
        new = np.where(lcm > top // x, top + 1, lcm * x)  # 上限で止める
        lcm = np.concatenate((lcm, new))
        need = np.concatenate((need, need + b))
        sign = np.concatenate((sign, -sign))

    def ok(L):
        count = L // lcm * sign
        count[0] = 0  # 空の集まり
        for i in range(N):  # 部分集合の合計
            c = count.reshape(-1, 2, 1 << i)
            c[:, 1] += c[:, 0]
        return bool((count >= need).all())

    low, high = 0, top
    while high - low > 1:
        mid = (low + high) // 2
        if ok(mid):
            high = mid
        else:
            low = mid
    print(high)


main()
