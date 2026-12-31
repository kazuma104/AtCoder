N = int(input())
powers = [2**i for i in range(30)]
good = [{0}]  # 0 桁は「何もない」
for d in range(1, 10):
    now = set()
    for p in powers:
        k = len(str(p))
        if k <= d:
            high = p * 10 ** (d - k)
            now |= {high + x for x in good[d - k]}
    good.append(now)
    if N <= len(now):
        print(sorted(now)[N - 1])
        break
    N -= len(now)
