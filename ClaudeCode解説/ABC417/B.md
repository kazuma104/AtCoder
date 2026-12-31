# ABC417 B - Search and Delete

[問題ページ](https://atcoder.jp/contests/abc417/tasks/abc417_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：あれば1つ消す**

## 問題の要約

小さい順の列 A に、M 回「B_i があれば、1 つだけ消す」を行った後の列を出力してください。

- N, M ≤ 100

## 考え方

リストの `remove(x)` は、最初に見つかった x を 1 つだけ消します。ないときはエラーになるので、`in` で先に確かめます。順番は変わりません。

## 小さい例で確認

入力
```text
9 4
1 2 2 3 3 5 6 7 7
2 7 5 9
```

出力
```text
1 2 3 3 6 7
```

2, 7, 5 が 1 つずつ消えます。

## コード

```python
N, M = map(int, input().split())
A = input().split()
for b in input().split():
    if b in A:
        A.remove(b)
print(*A)
```

計算量：O(NM)

## 間違えやすいところ

- 同じ値を全部消してはいけません。

## 覚えておきたいこと

1 つだけ消すのは `remove`。
