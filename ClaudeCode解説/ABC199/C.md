# ABC199 C - IPFL

[問題ページ](https://atcoder.jp/contests/abc199/tasks/abc199_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：入れ替えたかどうかを覚える**

## 問題の要約

長さ 2N の文字列に、「2文字を入れ替える」「前半と後半を入れ替える」という操作を Q 回行います。最後の文字列を答えてください。

- N ≤ 2×10^5、Q ≤ 3×10^5

## 考え方

前半と後半の入れ替えを毎回行うと、1回に O(N) かかります。

そこで、実際には入れ替えず、「**今、入れ替わっているか**」だけを覚えておきます。

入れ替わっているときの A 文字目は、本当は

- A が前半 → 後半の `A + N` 文字目
- A が後半 → 前半の `A − N` 文字目

にあります。まとめると、`(A + N) を 2N で割った余り` です（0 から数える場合）。

最後に、入れ替わっていたら1回だけ実際に入れ替えます。

## 小さい例で確認

入力
```text
2
FLIP
2
2 0 0
1 1 4
```

出力
```text
LPFI
```

IPFL の1文字目と4文字目を入れ替えて LPFI です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
S = list(input().strip())
flipped = False
for _ in range(int(input())):
    t, a, b = map(int, input().split())
    if t == 1:
        a -= 1
        b -= 1
        if flipped:
            a = (a + N) % (2 * N)
            b = (b + N) % (2 * N)
        S[a], S[b] = S[b], S[a]
    else:
        flipped = not flipped
if flipped:
    S = S[N:] + S[:N]
print("".join(S))
```

計算量：O(N + Q)

## 間違えやすいところ

- 文字列はそのままでは書き換えられないので、リストに変えます。

## 覚えておきたいこと

全体を動かす操作は、**動いたことだけを記録**して、場所を読み替える。
