# ABC287 D - Match or Not

[問題ページ](https://atcoder.jp/contests/abc287/tasks/abc287_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前からの一致と、後ろからの一致**

## 問題の要約

英小文字と「?」（どの文字にもなれる）の文字列 S と T があります。x = 0〜|T| のそれぞれについて、「S の最初の x 文字と最後の |T| − x 文字をつなげたもの」が T と一致できるか答えてください。

- |T| < |S| ≤ 3×10^5

## 考え方

x を決めると、くらべるのは

- T の最初の x 文字と、S の最初の x 文字
- T の残りと、S の最後の `|T| − x` 文字

の2つです。x ごとに全部くらべると遅いので、先に準備します。

- `front[x]` = 最初の x 文字が、全部一致できるか（前から順に調べる）
- `back[x]` = T の x 文字目から後ろが、S の後ろと全部一致できるか（後ろから順に調べる）

答えは、`front[x]` と `back[x]` の両方が正しいかどうかです。

2つの文字は、同じか、どちらかが「?」なら一致できます。

## 小さい例で確認

入力
```text
a?c
b?
```

出力
```text
Yes
No
No
```

x = 0 は「?c」と「b?」で一致できます。

## コード

```python
S = input()
T = input()
n = len(T)


def match(a, b):
    return a == b or a == "?" or b == "?"


front = [True] * (n + 1)
for i in range(n):
    front[i + 1] = front[i] and match(S[i], T[i])
back = [True] * (n + 1)
shift = len(S) - n
for i in range(n - 1, -1, -1):
    back[i] = back[i + 1] and match(S[shift + i], T[i])
for x in range(n + 1):
    print("Yes" if front[x] and back[x] else "No")
```

計算量：O(|S|)

## 間違えやすいところ

- x は 0 から |T| までなので、答えは |T| + 1 行です。

## 覚えておきたいこと

「前から x 個、残りは後ろから」は、**前からの結果と後ろからの結果**を用意して合わせる。
