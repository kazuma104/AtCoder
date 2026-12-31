# ABC445 B - Center Alignment

[問題ページ](https://atcoder.jp/contests/abc445/tasks/abc445_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左右に同じ数だけ点を足す**

## 問題の要約

奇数の長さの文字列が N 個あります。一番長いものの長さ m に合わせて、左右に同じ個数の `.` を足して出力してください。

## 考え方

片側に足す個数は `(m − 長さ) // 2` です。どちらも奇数なので、差は偶数になり、必ず割り切れます。

## 小さい例で確認

入力
```text
2
abc
abcde
```

出力
```text
.abc.
abcde
```

1 個ずつ足します。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
m = max(map(len, S))
for s in S:
    d = "." * ((m - len(s)) // 2)
    print(d + s + d)
```

計算量：O(Nm)

## 間違えやすいところ

- 全部読み終わらないと、m が分かりません。

## 覚えておきたいこと

真ん中にそろえるには、**差の半分ずつ**。
