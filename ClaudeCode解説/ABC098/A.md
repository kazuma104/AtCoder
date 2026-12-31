# ABC098 A - Add Sub Mul

[問題ページ](https://atcoder.jp/contests/abc098/tasks/abc098_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの中の最大**

## 問題の要約

A + B、A − B、A × B の中で、最大の値を求めてください。

## 考え方

3 つを計算して `max` に入れます。

## 小さい例で確認

入力
```text
3 1
```

出力
```text
4
```

4, 2, 3 です。

## コード

```python
A, B = map(int, input().split())
print(max(A + B, A - B, A * B))
```

計算量：O(1)

## 間違えやすいところ

- マイナスの数もあるので、場合分けで考えるより、全部計算する方が安全です。

## 覚えておきたいこと

`max` は、いくつでも並べられる。
