# ABC335 B - Tetrahedral Number

[問題ページ](https://atcoder.jp/contests/abc335/tasks/abc335_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3重の繰り返し**

## 問題の要約

`x + y + z ≤ N` となる 0 以上の整数の組を、辞書順に全部出力してください。

- N ≤ 21

## 考え方

x, y, z の順に、小さい方から繰り返せば、自然に辞書順になります。y と z の範囲を、残りの大きさまでにすると、条件を調べる必要もありません。

## 小さい例で確認

入力
```text
1
```

出力
```text
0 0 0
0 0 1
0 1 0
1 0 0
```

4 組です。

## コード

```python
N = int(input())
for x in range(N + 1):
    for y in range(N - x + 1):
        for z in range(N - x - y + 1):
            print(x, y, z)
```

計算量：O(N³)

## 間違えやすいところ

- 範囲の終わりに `+ 1` が必要です。

## 覚えておきたいこと

外側から順に小さく繰り返すと、**辞書順**になる。
