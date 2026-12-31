from bisect import bisect_left, insort

N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
C = list(map(int, input().split()))
D = list(map(int, input().split()))
chocolates = sorted(zip(A, B), reverse=True)
boxes = sorted(zip(C, D))  # 後ろから取り出す
buckets = []  # 使える箱の横（小さい順）を、短いリストに分けたもの
last = []  # それぞれのバケットの最後の数


def add(x):
    if not buckets:
        buckets.append([x])
        last.append(x)
        return
    i = min(bisect_left(last, x), len(last) - 1)
    bucket = buckets[i]
    insort(bucket, x)
    last[i] = bucket[-1]
    if len(bucket) > 2000:  # 長くなったら半分に分ける
        buckets[i:i + 1] = [bucket[:1000], bucket[1000:]]
        last[i:i + 1] = [bucket[999], bucket[-1]]


answer = "Yes"
for a, b in chocolates:
    while boxes and boxes[-1][0] >= a:
        add(boxes.pop()[1])
    i = bisect_left(last, b)
    if i == len(last):  # b 以上の箱がない
        answer = "No"
        break
    bucket = buckets[i]
    bucket.pop(bisect_left(bucket, b))
    if bucket:
        last[i] = bucket[-1]
    else:
        del buckets[i], last[i]
print(answer)
