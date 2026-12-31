# ABC219 C - Neo-lexicographic Ordering

[問題ページ](https://atcoder.jp/contests/abc219/tasks/abc219_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字を置き換えて並べ替える**

## 問題の要約

アルファベットの新しい順番 X が決まっています。N 人の名前を、この順番の辞書順に並べ替えてください。

- N ≤ 50000

## 考え方

新しい順番で i 番目の文字を、**普通の i 番目の文字（a, b, c, …）に置き換え**ます。すると、普通の辞書順で並べ替えるだけでよくなります。

Python では `str.maketrans` で置き換えの表を作り、`translate` で置き換えます。これを `sort` の `key` に使えば、元の名前のまま並べ替えられます。

## 小さい例で確認

入力
```text
bacdefghijklmnopqrstuvwxyz
2
ab
b
```

出力
```text
b
ab
```

b の方が a より前の順番です。

## コード

```python
X = input()
table = str.maketrans(X, "abcdefghijklmnopqrstuvwxyz")
N = int(input())
names = [input() for _ in range(N)]
names.sort(key=lambda s: s.translate(table))
print("\n".join(names))
```

計算量：O(N log N)

## 間違えやすいところ

- 置き換えの向きに注意します（X の文字 → 普通の順番の文字）。

## 覚えておきたいこと

特別な順番での並べ替えは、**普通の順番に置き換えたもの**を key にする。
