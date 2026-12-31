# ABC419 B - Get Min

[問題ページ](https://atcoder.jp/contests/abc419/tasks/abc419_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最小を取り出す**

## 問題の要約

空の袋に、Q 個の命令を行います。`1 x` は x のボールを入れる、`2` は一番小さいボールを取り出して、その数を出力する、です。

- Q ≤ 100

## 考え方

最小をくり返し取り出すのは、**優先度つきキュー（ヒープ）** が得意です。Python の `heapq` を使います。Q が小さいので、リストの `min` と `remove` でも間に合います。

## 小さい例で確認

入力
```text
5
1 6
1 7
2
1 1
2
```

出力
```text
6
1
```

6 と 7 の小さい方は 6 です。

## コード

```python
from heapq import heappush, heappop

h = []
for _ in range(int(input())):
    q = input().split()
    if q[0] == "1":
        heappush(h, int(q[1]))
    else:
        print(heappop(h))
```

計算量：O(Q log Q)

## 間違えやすいところ

- 整数に直してから入れないと、文字列の順になってしまいます。

## 覚えておきたいこと

最小を取り出し続けるのは `heapq`。
