# ABC237 C - kasaka

[問題ページ](https://atcoder.jp/contests/abc237/tasks/abc237_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両端の a を数える**

## 問題の要約

文字列 S の先頭に、a を好きなだけ付けて回文にできるか判定してください。

- |S| ≤ 10^6

## 考え方

S の先頭に続く a の個数を x、最後に続く a の個数を y とします。

- x > y なら、先頭の a を減らすことはできないので、できない
- x ≤ y なら、先頭に y − x 個の a を付けて、両端の個数をそろえるのが一番良い

両端の a を全部取り除いた真ん中の部分が回文なら、できます。

## 小さい例で確認

入力
```text
kasaka
```

出力
```text
Yes
```

akasaka になります。

## コード

```python
S = input()
x = len(S) - len(S.lstrip("a"))
y = len(S) - len(S.rstrip("a"))
middle = S.strip("a")
print("Yes" if x <= y and middle == middle[::-1] else "No")
```

計算量：O(|S|)

## 間違えやすいところ

- 全部 a のときは、もともと回文です（x = y、真ん中は空）。

## 覚えておきたいこと

「先頭に付ける」問題は、**付けられる文字を両端から取り除いて**考える。
