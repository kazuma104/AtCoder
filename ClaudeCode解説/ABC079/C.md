# ABC079 C - Train Ticket

[問題ページ](https://atcoder.jp/contests/abc079/tasks/abc079_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：bit全探索**

## 問題の要約

4つの数字 A, B, C, D の間に `+` か `−` を入れて、答えが7になる式を作ってください。

## 考え方

符号は3か所で、それぞれ2通りなので、全部で 8 通りです。全部試します。

`itertools.product("+-", repeat=3)` で、3つの符号の組み合わせを全部作れます。

## 小さい例で確認

入力
```text
1123
```

出力
```text
1+1+2+3=7
```

1+1+2+3 = 7 で、最初の組み合わせで見つかります。

## コード

```python
from itertools import product

A, B, C, D = map(int, input())

for ops in product("+-", repeat=3):
    total = A
    for op, x in zip(ops, (B, C, D)):
        if op == "+":
            total += x
        else:
            total -= x
    if total == 7:
        print(f"{A}{ops[0]}{B}{ops[1]}{C}{ops[2]}{D}=7")
        break
```

計算量：O(2³)

## 間違えやすいところ

- 最後の `=7` も出力します。
- 見つかったら `break` で止めます。2つ以上出力してはいけません。

## 覚えておきたいこと

選択肢が2つで場所が少なければ、**全部の組み合わせ**を試す。
