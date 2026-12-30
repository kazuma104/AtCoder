# ABC245 E - Wrapping Chocolate

[問題ページ](https://atcoder.jp/contests/abc245/tasks/abc245_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きいチョコから、ぎりぎりの箱に入れる**

## 問題の要約

N 枚のチョコ（縦 A_i、横 B_i）を、M 個の箱（縦 C_i、横 D_i）に1枚ずつ入れます。縦も横も箱以下でなければなりません（回転はだめ）。全部入れられるか判定してください。

- N ≤ M ≤ 2×10^5

## 考え方

縦の条件は、並べ替えで片付けます。

1. チョコも箱も、縦の**大きい順**に見る
2. チョコ（縦 A）を入れるとき、縦が A 以上の箱を全部「使える箱」に加える。この後のチョコは縦がもっと小さいので、使える箱はずっと使える
3. 使える箱の中から、横が B 以上で**一番小さい**箱を使う（大きい箱は残しておく方が得）

「使える箱の横の長さ」を並んだ列で持ち、二分探索で探して取り除きます。長いリストの途中に入れるのは遅いので、長さ 2000 以下の**短いリスト（バケット）**に分けて持ちます。

## 小さい例で確認

入力
```text
2 2
2 3
5 2
4 3
3 6
```

出力
```text
Yes
```

チョコ (3,2) を箱 (4,3) に、(2,5) を箱 (3,6) に入れます。

## コード

```python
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
```

計算量：O(M × (log M + バケットの長さをずらす時間))

## 間違えやすいところ

- 縦の小さい順に見ると、使える箱がだんだん減ってしまい、扱いにくくなります。

## 覚えておきたいこと

条件が2つあるときは、**1つを並べ替え**で片付け、もう1つは**ぎりぎりを選ぶ**。
