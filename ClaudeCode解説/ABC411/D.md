# ABC411 D - Conflict 2

[問題ページ](https://atcoder.jp/contests/abc411/tasks/abc411_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字列を写さず、「どの続きか」だけを覚える**

## 問題の要約

サーバーと N 台の PC が文字列を持っています。「PC p にサーバーの文字列を写す」「PC p の最後に s を付ける」「サーバーに PC p の文字列を写す」を Q 回行った後の、サーバーの文字列を答えてください。

- N, Q ≤ 2×10^5、s の長さの合計 ≤ 10^6

## 考え方

文字列を本当に写すと、長い文字列を何回も写して、間に合いません。

そこで、「文字列を付ける」たびに、新しい**番号**を作り、

- `parent[番号]` = 付ける前の文字列の番号
- `text[番号]` = 付けた文字列

を覚えます。PC やサーバーは、番号を1つ持つだけです。写すのは、番号を写すだけで済みます。

最後に、サーバーの番号から親をたどって `text` を集め、逆の順につなげます。

## 小さい例で確認

入力
```text
2 6
2 1 at
3 1
2 2 on
1 2
2 2 coder
3 2
```

出力
```text
atcoder
```

サーバーの "at" を PC 2 に写し、"coder" を付けます。

## コード

```python
import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
parent = [0]
text = [""]
have = [0] * (N + 1)  # 0 番はサーバー
for _ in range(Q):
    q = input().split()
    p = int(q[1])
    if q[0] == "1":
        have[p] = have[0]
    elif q[0] == "2":
        parent.append(have[p])
        text.append(q[2])
        have[p] = len(text) - 1
    else:
        have[0] = have[p]
parts = []
v = have[0]
while v:
    parts.append(text[v])
    v = parent[v]
print("".join(reversed(parts)))
```

計算量：O(N + Q + 長さの合計)

## 間違えやすいところ

- 付けた文字列は、逆の順に集まるので、最後に逆にします。

## 覚えておきたいこと

「写す」がたくさんある問題は、**前の状態への矢印**だけを持つ。
