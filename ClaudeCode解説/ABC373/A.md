# ABC373 A - September

[問題ページ](https://atcoder.jp/contests/abc373/tasks/abc373_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さと番号が同じか**

## 問題の要約

12 個の文字列のうち、i 番目の長さがちょうど i であるものの個数を求めてください。

## 考え方

1 から 12 まで順に、長さをくらべます。

## 小さい例で確認

入力
```text
january
february
march
april
may
june
july
august
september
october
november
december
```

出力
```text
1
```

september が 9 文字で 9 番目です。

## コード

```python
print(sum(len(input()) == i for i in range(1, 13)))
```

計算量：O(1)

## 間違えやすいところ

- 番号は 1 から 12 です。

## 覚えておきたいこと

番号と一緒にくり返すのは `range(1, n + 1)`。
