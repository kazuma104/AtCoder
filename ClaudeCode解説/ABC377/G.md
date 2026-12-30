# ABC377 G - Edit to Match

[問題ページ](https://atcoder.jp/contests/abc377/tasks/abc377_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：トライ木の頂点に、一番近い終わりを記録する**

## 問題の要約

文字列 S_1, …, S_N があります。k ごとに、S_k の末尾を消したり、末尾に文字を足したりして（1回のコスト 1）、空文字列か S_1〜S_{k−1} のどれかと同じにする最小のコストを求めてください。

- 長さの合計 ≤ 2×10^5

## 考え方

S_k を別の文字列 S_j に変えるには、「共通の先頭部分」まで末尾を消して、そこから S_j の残りを足します。共通の先頭部分の長さを d とすると、コストは `(|S_k| − d) + (|S_j| − d)` です。

先頭部分は、**トライ木**の頂点で表せます。頂点ごとに、

`near[v]` = v を通る（今までの）文字列の、v から終わりまでの長さの最小

を記録しておきます。すると、S_k の答えは、S_k の道の上の頂点 v について、`(|S_k| − 深さ) + near[v]` の最小です。

根は、空文字列が使えるので `near = 0` です。

答えを求めた後で、S_k の道の near を新しくします。

## 小さい例で確認

入力
```text
3
abc
abcd
ab
```

出力
```text
3
1
1
```

abcd は1文字消せば abc に、ab は c を足せば abc になります。

## コード

```python
import sys


def main():
    S = sys.stdin.read().split()[1:]
    go = {}  # 頂点 * 128 + 文字 -> 次の頂点
    near = [0]
    out = []
    for s in S:
        rest = len(s)  # 今の頂点より後ろの文字数
        best = rest
        v = 0
        for c in s.encode():
            rest -= 1
            key = v * 128 + c
            v = go.get(key)
            if v is None:
                v = len(near)
                go[key] = v
                near.append(rest)
            else:
                if rest + near[v] < best:
                    best = rest + near[v]
                if rest < near[v]:
                    near[v] = rest
        out.append(best)
    print("\n".join(map(str, out)))


main()
```

計算量：O(長さの合計)

## 間違えやすいところ

- S_k 自身とくらべてはいけません。新しく作った頂点は、答えの計算に使わないようにします。

## 覚えておきたいこと

「末尾だけを変える」文字列の距離は、**トライ木の上の距離**。頂点ごとに一番近いものを記録する。
