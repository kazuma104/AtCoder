N = int(input())
a = list(map(int, input().split()))
total = N * (N + 1) // 2  # 区間の数


def enough(x):
    # 中央値が x 以上の区間が、半分以上あるか
    seen = [0] * (2 * N + 1)  # 累積和ごとの、出てきた回数
    v = N  # マイナスにならないよう、N だけずらす
    seen[v] = 1
    lower = 1  # 今までに出た累積和で、v 以下のものの個数
    count = 0
    for y in a:
        if y >= x:
            v += 1
            lower += seen[v]
        else:
            lower -= seen[v]
            v -= 1
        count += lower
        seen[v] += 1
        lower += 1
    return count * 2 >= total


values = sorted(set(a))
ok, ng = 0, len(values)
while ng - ok > 1:
    mid = (ok + ng) // 2
    if enough(values[mid]):
        ok = mid
    else:
        ng = mid
print(values[ok])
