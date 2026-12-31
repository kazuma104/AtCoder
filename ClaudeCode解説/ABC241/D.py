import sys
from bisect import bisect_left, bisect_right, insort
input = sys.stdin.readline

buckets = []  # 短いリストに分けた A
last = []  # それぞれのバケットの最後の数
for _ in range(int(input())):
    query = list(map(int, input().split()))
    x = query[1]
    if query[0] == 1:
        if not buckets:
            buckets.append([x])
            last.append(x)
            continue
        i = min(bisect_left(last, x), len(last) - 1)
        insort(buckets[i], x)
        last[i] = buckets[i][-1]
        if len(buckets[i]) > 2000:  # 長くなったら半分に分ける
            b = buckets[i]
            buckets[i:i + 1] = [b[:1000], b[1000:]]
            last[i:i + 1] = [b[999], b[-1]]
    elif query[0] == 2:
        i = bisect_right(last, x)  # x より大きい数がある最初のバケット
        near = buckets[i - 1][-5:] if i > 0 else []
        if i < len(buckets):
            j = bisect_right(buckets[i], x)
            near = near + buckets[i][max(0, j - 5):j]
        k = query[2]
        print(near[-k] if len(near) >= k else -1)
    else:
        i = bisect_left(last, x)  # x 以上の数がある最初のバケット
        near = []
        if i < len(buckets):
            j = bisect_left(buckets[i], x)
            near = buckets[i][j:j + 5]
            if i + 1 < len(buckets):
                near = near + buckets[i + 1][:5]
        k = query[2]
        print(near[k - 1] if len(near) >= k else -1)
