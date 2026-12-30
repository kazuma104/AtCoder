# ABC416 G - Concat (1st)

[問題ページ](https://atcoder.jp/contests/abc416/tasks/abc416_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろから作り、ずらした自分自身と比べる**

## 問題の要約

N 個の文字列から、同じものを何回選んでもよいので、ちょうど K 個を選んでつなげます。辞書順で一番小さいものを求めてください。

- N, K ≤ 10^5、文字列の長さ ≤ 10

## 考え方

### 後ろから作る

最初に S_i を選ぶなら、残りの K − 1 個は、一番小さいものにするのがよいです。だから、K 個の答えを `F_K` とすると、

```
F_K = min_i ( S_i + F_{K−1} )
```

つまり、F の**前に**、1つずつ文字列を付けていきます。

### 候補を減らす

同じ長さの文字列なら、辞書順で一番小さいものだけが候補です。だから、候補は長さ 1〜10 の、多くても 10 個です。

### 速くくらべる

`S_i + F` と `S_j + F` をくらべます（S_i の方が短く、差が d 文字）。S_j の長さの分は、直接くらべられます。そこまで同じなら、残りは、

```
F  と  F の d 文字目以後
```

をくらべることになります。そこで、d = 1〜9 について、「F と、F を d 文字ずらしたものが、最初の何文字まで同じか」（`lcp[d]`）を、いつも持っておきます。

F の前に s を付けたときは、新しい F の最初の |s| 文字だけを調べ、全部同じなら、前の `lcp[d]` に |s| を足すだけです。

F は前にのびていくので、逆の順のリストで持ちます。

## 小さい例で確認

入力
```text
4 3
abc
ac
ab
ab
```

出力
```text
ababab
```

どこでも ab を選ぶのが一番小さくなります。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    N, K = int(data[0]), int(data[1])
    shortest = {}
    for s in data[2:]:
        n = len(s)
        if n not in shortest or s < shortest[n]:
            shortest[n] = s
    candidates = [shortest[n] for n in sorted(shortest)]
    rev = []  # F を逆の順に並べたもの
    head = ""  # F の最初の 20 文字
    lcp = [0] * 10
    for _ in range(K):
        n = len(rev)
        best = candidates[0]
        for s in candidates[1:]:  # best の方が短い
            d = len(s) - len(best)
            x = (best + head)[:len(s)]
            if len(x) < len(s):  # best + F の方が短く終わる
                if s[:len(x)] < x:
                    best = s
                continue
            if s != x:
                if s < x:
                    best = s
                continue
            # s + F と best + F は、最初の |s| 文字が同じ。F と F[d:] をくらべる
            m = lcp[d]
            if m < n - d and rev[n - 1 - m] < rev[n - 1 - m - d]:
                best = s
        size = len(best)
        text = best + head
        for d in range(1, 10):
            m = 0
            while m < size and m + d < len(text) and text[m] == text[m + d]:
                m += 1
            lcp[d] = m + lcp[d] if m == size else m
        rev.extend(reversed(best))
        head = text[:20]
    print("".join(reversed(rev)))


main()
```

計算量：O(N + K × 100)

## 間違えやすいところ

- 一番小さい文字列を K 個並べればよい、とは限りません（例：`b` と `ba` では、`ba` を使う方が小さくなることがある）。

## 覚えておきたいこと

同じ文字列をずらしてくらべるときは、**「何文字まで同じか」を、のばすたびに直して持つ**。
