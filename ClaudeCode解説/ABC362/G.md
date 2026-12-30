# ABC362 G - Count Substring Query

[問題ページ](https://atcoder.jp/contests/abc362/tasks/abc362_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：質問の文字列を全部まとめて、S を1回だけ流す**

## 問題の要約

文字列 S と Q 個の文字列 T_i があります。それぞれの T_i が、S の中に部分文字列として何回現れるか答えてください。

- |S| ≤ 5×10^5、T_i の長さの合計 ≤ 5×10^5

## 考え方

**エイホ・コラシック法**を使います。

1. 全部の T_i を1つの**トライ木**に入れる
2. それぞれの頂点に、「失敗したときの行き先」（今の文字列の後ろの部分で、トライ木にある一番長いもの）を付ける。これで、どの文字が来ても、次の頂点がすぐに分かる
3. S を1文字ずつ流して、通った頂点を数える
4. 頂点 v にいるときは、v の失敗の行き先の文字列も、同時に現れている。だから、深い頂点から順に、回数を失敗の行き先に足していく

T_i の答えは、T_i の最後の頂点の回数です。

頂点は約50万個で、26 文字分の行き先を1つの配列にまとめて持ちます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
missisippi
5
i
s
a
is
missisippi
```

出力
```text
4
3
0
2
1
```

公式の例と同じです。

## コード

```python
import sys
from array import array


def main():
    S, _, *T = sys.stdin.buffer.read().split()
    total = sum(map(len, T)) + 1
    go = array("i", [0]) * (26 * total)  # go[26 v + c] = 次の頂点
    n = 1
    end = []
    for t in T:
        v = 0
        for c in t:
            p = 26 * v + c - 97
            u = go[p]
            if u == 0:
                u = n
                go[p] = u
                n += 1
            v = u
        end.append(v)
    fail = [0] * n
    order = [go[c] for c in range(26) if go[c]]  # 根の子
    for v in order:
        f = 26 * fail[v]
        p = 26 * v
        for c in range(26):
            u = go[p + c]
            if u:
                fail[u] = go[f + c]
                order.append(u)
            else:
                go[p + c] = go[f + c]
    count = [0] * n
    v = 0
    for c in S:
        v = go[26 * v + c - 97]
        count[v] += 1
    for v in reversed(order):
        count[fail[v]] += count[v]
    print("\n".join(str(count[v]) for v in end))


main()
```

計算量：O(26 × （T の長さの合計） + |S|)

## 間違えやすいところ

- 1つずつ探すと、T が短くて多いとき、`Q × |S|` 回になります。

## 覚えておきたいこと

たくさんの文字列を同時に探すには、**エイホ・コラシック法**。
