# ABC428 F - Pyramid Alignment

[問題ページ](https://atcoder.jp/contests/abc428/tasks/abc428_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ方にそろったかたまりを、スタックに積む**

## 問題の要約

N 個の区間があり、区間 i は長さ W_i（W_1 < W_2 < …）で、最初は左はしが全部 0 です。「番号が v 以下の区間を、区間 v の左はしにそろえる」「右はしにそろえる」「x + 0.5 を含む区間の個数を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

### いつも入れ子

最初、区間は入れ子（1 が 2 の中、2 が 3 の中、…）です。そろえる操作をしても、v 以下の区間は全部、区間 v の中に入るので、ずっと入れ子のままです。

だから、x を含む区間は、「ある番号以上の全部」です。x を含む一番小さい番号を探せばよいです。

### 同じ方にそろったかたまり

操作で、1〜v 番目は「同じ場所に、左か右のはしがそろった」1つのかたまりになります。前にあったかたまりのうち、v 以下のものは全部消え、v を含むかたまりは、v + 1 以後だけが残ります。

かたまりを `(一番大きい番号, 左右どちらか, そろった場所)` として、番号の大きい方から**スタック**に積みます。操作のたびに、上から取り除いて、新しく1つ積むだけです。

### 質問

入れ子なので、「かたまりの一番大きい区間が x を含むか」は、スタックの下から順に、含む・含まないと1回だけ変わります。**二分探索**でかたまりを決め、その中では、必要な長さ以上の W を二分探索で探します。

## 小さい例で確認

入力
```text
3
2 5 9
5
3 4
2 2
3 4
1 2
3 1
```

出力
```text
2
3
3
```

最初は (0,2), (0,5), (0,9) で、4.5 は 2 つに含まれます。区間 1 が (3,5) に動くと 3 つになります。

## コード

```python
import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    W = [0] + data[1:1 + N]
    # スタック：かたまりの一番大きい番号、右にそろっているか、そろった場所
    last, right, place = [N], [False], [0]

    def interval(k, v):  # かたまり k にある区間 v の、左はしと右はし
        if right[k]:
            return place[k] - W[v], place[k]
        return place[k], place[k] + W[v]

    out = []
    for i in range(2 + N, 2 + N + 2 * data[1 + N], 2):
        kind, v = data[i], data[i + 1]
        if kind < 3:
            # v を含むかたまりは、last が v 以上の、一番上のもの
            while last[-1] < v:
                last.pop()
                right.pop()
                place.pop()
            l, r = interval(len(last) - 1, v)
            if last[-1] == v:
                last.pop()
                right.pop()
                place.pop()
            last.append(v)
            right.append(kind == 2)
            place.append(r if kind == 2 else l)
        else:
            x = v
            low, high = -1, len(last)  # low までは含む、high からは含まない
            while high - low > 1:
                m = (low + high) // 2
                l, r = interval(m, last[m])
                if l <= x < r:
                    low = m
                else:
                    high = m
            if low < 0:
                out.append(0)
                continue
            need = place[low] - x if right[low] else x - place[low] + 1
            smallest = last[low + 1] + 1 if low + 1 < len(last) else 1
            k = bisect_left(W, need, smallest, last[low] + 1)
            out.append(N - k + 1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- v を含むかたまりを消すときも、v より大きい番号の分は残します。

## 覚えておきたいこと

「1〜v をまとめてそろえる」操作は、**かたまりのスタック**。入れ子なら、含むかどうかは二分探索。
