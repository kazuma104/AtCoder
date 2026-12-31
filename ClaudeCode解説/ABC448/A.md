# ABC448 A - chmin

[問題ページ](https://atcoder.jp/contests/abc448/tasks/abc448_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：今までの最小を更新したか**

## 問題の要約

列 A と整数 X があります。A_i を順に見て、A_i < X なら X を A_i に変えて 1、違えば 0 を出力してください。

## 考え方

書かれた通りです。X は「今までの最小」になります。

## 小さい例で確認

入力
```text
4 5
6 3 3 1
```

出力
```text
0
1
0
1
```

X は 5 → 3 → 1 と変わります。

## コード

```python
N, X = map(int, input().split())
for a in map(int, input().split()):
    if a < X:
        X = a
        print(1)
    else:
        print(0)
```

計算量：O(N)

## 間違えやすいところ

- 同じ値のときは 0 です。

## 覚えておきたいこと

今までの最小を持つのは、よく使う形。
