# ABC258 C - Rotation

[問題ページ](https://atcoder.jp/contests/abc258/tasks/abc258_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字列を動かさず、先頭の位置を動かす**

## 問題の要約

文字列 S に、「最後の文字を先頭に移すことを x 回行う」「x 番目の文字を答える」を Q 回行います。

- N, Q ≤ 5×10^5

## 考え方

本当に文字列を動かすと、1回に N 文字の移動が必要で遅いです。

代わりに、「**今の先頭が、元の文字列のどこか**」を変数 `head` で覚えます。最後の文字を先頭に移すことは、head を1つ前に動かすことと同じです。

- x 回の移動 → `head = head − x`
- x 番目の文字 → `S[(head + x − 1) を N で割った余り]`

## 小さい例で確認

入力
```text
3 3
abc
2 2
1 1
2 2
```

出力
```text
b
a
```

1回動かすと cab なので、2番目は a です。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
S = input().strip()
head = 0
for _ in range(Q):
    t, x = map(int, input().split())
    if t == 1:
        head -= x
    else:
        print(S[(head + x - 1) % N])
```

計算量：O(N + Q)

## 間違えやすいところ

- head はマイナスになりますが、Python の `%` は 0 以上の余りを返すので、そのまま使えます。

## 覚えておきたいこと

全体を回す操作は、**先頭の位置だけを動かす**。
