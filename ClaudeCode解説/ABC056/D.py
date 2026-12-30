N, K = map(int, input().split())
a = sorted(map(int, input().split()))
mask = (1 << K) - 1  # 合計 0 ~ K-1 だけを残す


def needed(i):
    # カード i が必要か
    if a[i] >= K:
        return True  # 1枚だけで K 以上になる
    bits = 1  # t 桁目が 1 なら、合計 t を作れる
    for j in range(N):
        if j != i and a[j] < K:
            bits |= bits << a[j] & mask
    return bits >> (K - a[i]) != 0


ng, ok = -1, N  # ok 番目以降は必要
while ok - ng > 1:
    mid = (ok + ng) // 2
    if needed(mid):
        ok = mid
    else:
        ng = mid
print(ok)
