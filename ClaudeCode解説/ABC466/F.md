# ABC466 F - Many Mod Calculation

[問題ページ](https://atcoder.jp/contests/abc466/tasks/abc466_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：0 から r までの、ひとかたまりのまま割っていく**

## 問題の要約

`f(x) = (…((x mod A_1) mod A_2)…) mod A_N` とします。1〜X の整数 x のうち、f(x) = 0 となるものの個数を求めてください（N の合計は 2×10^5 以下）。

- X, A_i ≤ 10^18

## 考え方

x を1つずつではなく、「0 〜 r の全部の値を1つずつ持つかたまり」として扱います。最初は、0〜X の1つです。

A で割った余りをとると、かたまり 0〜r（r ≥ A のとき）は、

- `0 〜 A − 1` のかたまりが `(r + 1) ÷ A`（切り捨て）個
- 残りの `0 〜 (r + 1) mod A − 1` のかたまりが 1 個

に分かれます。どれも 0 から始まるかたまりです。

同じかたまりは、「r と個数」でまとめます。A より大きい r のかたまりだけを処理すればよいので、**優先度付きキュー**で、大きい方から取り出します。

残りの長さは、もとの半分より短くなります。だから、1つのかたまりが分かれる回数は log X 回以下です。

最後に、どのかたまりにも 0 がちょうど1つあるので、**かたまりの個数の合計**が、f(x) = 0 となる x の個数です。x = 0 の分の 1 を引きます。

## 小さい例で確認

入力
```text
1
2 10
4 3
```

出力
```text
4
```

0〜10 は、0〜3 が 2 個と 0〜2 が 1 個になります。0〜3 は、3 で割ると 0〜2 と 0〜0 に分かれるので、かたまりは 5 個です。0 の分を引いて 4 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, X = data[p], data[p + 1]
        heap = [(-(X + 1), 1)]  # (-長さ, 個数)
        for a in data[p + 2:p + 2 + N]:
            whole = 0
            while heap and -heap[0][0] > a:
                n, c = heappop(heap)
                q, r = divmod(-n, a)
                whole += q * c
                if r:
                    heappush(heap, (-r, c))
            if whole:
                heappush(heap, (-a, whole))
        p += 2 + N
        out.append(sum(c for n, c in heap) - 1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log X log N)

## 間違えやすいところ

- 長さ `r + 1` がちょうど A で割り切れるときは、残りのかたまりはありません。

## 覚えておきたいこと

「0 から続く範囲」は、余りをとっても**0 から続く範囲に分かれる**。まとめて持てば、数が増えない。
