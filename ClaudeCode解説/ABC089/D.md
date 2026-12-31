# ABC089 D - Practical Skill Test

[問題ページ](https://atcoder.jp/contests/abc089/tasks/abc089_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：飛び飛びの累積和**

## 問題の要約

H×W のマスに 1〜HW の数が1つずつ書かれています。数 L のマスから始め、`+D` した数のマスへ瞬間移動を R まで繰り返します。1回の費用は縦横の距離の合計です。費用の合計を Q 回答えてください。

- H, W ≤ 300、Q ≤ 10^5

## 考え方

質問のたびに移動を追うと、D = 1 のとき最大9万回かかり、間に合いません。

そこで、**累積和**を「D ずつ飛びながら」作ります。

```
cost[x] = cost[x − D] + (x−D のマスから x のマスまでの距離)
```

これは「D で割った余りが同じ数の、一番小さいものから x まで」の費用の合計です。L から R までの費用は、引き算で求まります。

```
cost[R] − cost[L]
```

## 小さい例で確認

入力
```text
2 2 1
1 4
3 2
2
1 4
2 3
```

出力
```text
5
1
```

1(1,1)→2(2,2) が2、2→3(2,1) が1、3→4(1,2) が2で、合計5です。

## コード

```python
import sys
input = sys.stdin.readline

H, W, D = map(int, input().split())
place = [None] * (H * W + 1)
for i in range(H):
    for j, a in enumerate(map(int, input().split())):
        place[a] = (i, j)

cost = [0] * (H * W + 1)
for x in range(D + 1, H * W + 1):
    i, j = place[x - D]
    y, z = place[x]
    cost[x] = cost[x - D] + abs(i - y) + abs(j - z)

Q = int(input())
for _ in range(Q):
    L, R = map(int, input().split())
    print(cost[R] - cost[L])
```

計算量：O(HW + Q)

## 間違えやすいところ

- L = R のときは 0 です。式のままで正しく計算できます。

## 覚えておきたいこと

累積和は、隣だけでなく**D ずつ飛ぶ**形でも作れる。
