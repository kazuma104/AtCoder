# ABC195 D - Shipping Center

[問題ページ](https://atcoder.jp/contests/abc195/tasks/abc195_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい箱から、一番価値の高い荷物**

## 問題の要約

N 個の荷物（大きさと価値）と M 個の箱があります。質問ごとに、箱 L〜R が使えません。残りの箱に1つずつ荷物を入れるときの、価値の合計の最大値を求めてください。

- N, M, Q ≤ 50

## 考え方

使える箱を**小さい順**に見て、その箱に入る荷物の中で、**一番価値の高いもの**を入れます。

小さい箱に入る荷物は、大きい箱にも入ります。だから、小さい箱で一番価値の高いものを使っても、後の箱が困ることはありません。

荷物を価値の高い順に並べておけば、最初に見つかった「まだ使っていなくて、入る荷物」を選ぶだけです。

## 小さい例で確認

入力
```text
2 2 1
1 5
3 9
2 4
2 2
```

出力
```text
5
```

箱1（大きさ2）だけなので、荷物1を入れます。

## コード

```python
N, M, Q = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]
items.sort(key=lambda item: -item[1])  # 価値の高い順
X = list(map(int, input().split()))

for _ in range(Q):
    l, r = map(int, input().split())
    boxes = sorted(X[:l - 1] + X[r:])
    used = [False] * N
    total = 0
    for box in boxes:
        for i, (w, v) in enumerate(items):
            if not used[i] and w <= box:
                used[i] = True
                total += v
                break
    print(total)
```

計算量：O(Q × N × M)

## 間違えやすいところ

- 大きい箱から先に入れると、小さい箱に入る荷物を取ってしまうことがあります。

## 覚えておきたいこと

箱に入れる問題は、**選べるものが少ない（小さい）箱から**決める。
