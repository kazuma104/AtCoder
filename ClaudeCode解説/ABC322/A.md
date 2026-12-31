# ABC322 A - First ABC 2

[問題ページ](https://atcoder.jp/contests/abc322/tasks/abc322_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初に出てくる場所**

## 問題の要約

文字列 S に、`ABC` が初めて出てくる場所（1 から数える）を求めてください（なければ −1）。

## 考え方

`find` は、見つからないときに −1 を返します。見つかったときだけ 1 を足します。

## 小さい例で確認

入力
```text
8
ABABCABC
```

出力
```text
3
```

3 文字目から ABC です。

## コード

```python
N = int(input())
x = input().find("ABC")
print(x + 1 if x >= 0 else -1)
```

計算量：O(N)

## 間違えやすいところ

- いつも 1 を足すと、ないときに 0 になります。

## 覚えておきたいこと

場所を探すのは `find`。
