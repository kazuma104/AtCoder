# ABC347 B - Substring

[問題ページ](https://atcoder.jp/contests/abc347/tasks/abc347_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分文字列を集合に入れる**

## 問題の要約

文字列 S の、空でない部分文字列（続いた部分）は何種類あるか求めてください。

- |S| ≤ 100

## 考え方

部分文字列は約 5000 通りなので、全部作って集合に入れ、個数を数えます。

## 小さい例で確認

入力
```text
yay
```

出力
```text
5
```

a, y, ay, ya, yay です。

## コード

```python
S = input()
n = len(S)
print(len({S[i:j] for i in range(n) for j in range(i + 1, n + 1)}))
```

計算量：O(|S|³)

## 間違えやすいところ

- 同じ文字列は 1 種類と数えます。

## 覚えておきたいこと

種類の数は**集合**。
