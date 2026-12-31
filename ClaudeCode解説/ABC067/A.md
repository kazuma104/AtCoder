# ABC067 A - Sharing Cookies

[問題ページ](https://atcoder.jp/contests/abc067/tasks/abc067_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの渡し方を調べる**

## 問題の要約

A 枚と B 枚のクッキーの缶があります。A 枚、B 枚、A + B 枚のどれかを、3 匹のヤギに同じ枚数ずつ分けられるなら `Possible`、できないなら `Impossible` を出力してください。

## 考え方

3 で割り切れれば同じ枚数に分けられます。3 通りのどれか 1 つでも割り切れればよいので、`or` でつなげます。

## 小さい例で確認

入力
```text
4 5
```

出力
```text
Possible
```

4 + 5 = 9 は 3 で割り切れます。

## コード

```python
A, B = map(int, input().split())
if A % 3 == 0 or B % 3 == 0 or (A + B) % 3 == 0:
    print("Possible")
else:
    print("Impossible")
```

計算量：O(1)

## 間違えやすいところ

- `A + B % 3` と書くと、B の余りだけに A を足してしまいます。かっこが必要です。

## 覚えておきたいこと

「どれか 1 つ」は `or`。
