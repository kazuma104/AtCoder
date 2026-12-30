# ABC029 C - Brute-force Attack

[問題ページ](https://atcoder.jp/contests/abc029/tasks/abc029_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全列挙**

## 問題の要約

a, b, c だけでできた長さ N の文字列を、辞書順に全部出力してください。

- N ≤ 8

## 考え方

1文字につき3通りなので、全部で 3^N 通り、最大 6561 個です。全部作れます。

`itertools.product("abc", repeat=N)` を使うと、N 個の位置すべてで a, b, c を試した組が作れます。しかも、元の並び `"abc"` が辞書順なので、結果も自然に**辞書順**で出てきます。

自分で書くなら、再帰で1文字ずつ増やす方法もあります。

## 小さい例で確認

入力
```text
1
```

出力
```text
a
b
c
```

長さが1なので、3つです。N = 2 なら aa, ab, ac, ba, ... , cc の9個になります。

## コード

```python
from itertools import product

N = int(input())
for letters in product("abc", repeat=N):
    print("".join(letters))
```

計算量：O(3^N × N)

## 間違えやすいところ

- `permutations`（順列）では、同じ文字を2回使えません。同じ文字を何度も使うなら `product` です。

## 覚えておきたいこと

「各位置で k 通り」の全列挙は `itertools.product`。
