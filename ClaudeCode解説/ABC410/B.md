# ABC410 B - Reverse Proxy

[問題ページ](https://atcoder.jp/contests/abc410/tasks/abc410_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番少ない箱を探す**

## 問題の要約

N 個の空の箱に、Q 個のボールを順に入れます。X_i ≥ 1 なら箱 X_i に、X_i = 0 なら、ボールが一番少ない箱（同じなら番号の小さい方）に入れます。それぞれのボールを入れた箱の番号を出力してください。

- N, Q ≤ 100

## 考え方

箱ごとの個数を持ち、書かれた通りに行います。`c.index(min(c))` は、最小の個数の中で、一番左の箱の場所を返します。

## 小さい例で確認

入力
```text
4 5
2 0 3 0 0
```

出力
```text
2 1 3 4 1
```

0 のときは、箱 1、4、1 に入ります。

## コード

```python
N, Q = map(int, input().split())
c = [0] * N
ans = []
for x in map(int, input().split()):
    if x == 0:
        x = c.index(min(c)) + 1
    c[x - 1] += 1
    ans.append(x)
print(*ans)
```

計算量：O(QN)

## 間違えやすいところ

- 番号は 1 から、リストは 0 から数えます。

## 覚えておきたいこと

`index` は**最初に見つかったもの**を返す。
