# ABC430 F - Back and Forth Filling

[問題ページ](https://atcoder.jp/contests/abc430/tasks/abc430_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：必ず左にある数と、必ず右にある数を数える**

## 問題の要約

1〜N の数を1列に並べます。S の i 文字目が L なら i + 1 は i より左、R なら右です。左から i 番目のマスに入る可能性のある数の個数を、全部の i について求めてください（N の合計は 3×10^5 以下）。

## 考え方

数 v について、「必ず v より左にある数」の個数を x、「必ず右にある数」の個数を y とすると、v が入れるのは `x + 1 〜 N − y` 番目です。条件は「隣同士の番号の左右」だけなので、この間のどこにでも入れることができます。

### x と y

- v + 1, v + 2, … が L, L, L, … と続く間は、どんどん左へ行くので、必ず v より左
- v − 1, v − 2, … は、S が R, R, R, … と続く間（v − 1 → v が右へ、つまり v − 1 は v より左）、必ず左

だから、x = （v の後に続く L の個数） + （v の前に続く R の個数）です。y は、L と R を逆にしたものです。

### 個数

数 v ごとに、`x + 1 〜 N − y` 番目に 1 を足します。**いもす法**でまとめて足せます。

## 小さい例で確認

入力
```text
1
5
LRLR
```

出力
```text
2 4 5 3 3
```

1 は「2 より右」だけなので 2〜5 番目、2 は「1 と 3 より左」なので 1〜3 番目に入れます。

## コード

```python
import sys
from itertools import accumulate


def main():
    data = sys.stdin.read().split()
    for t in range(int(data[0])):
        N, S = int(data[1 + 2 * t]), data[2 + 2 * t]
        left = [0] * N  # 必ず左にある数の個数
        right = [0] * N
        l = r = 0  # 前に続く L、R の個数
        for v in range(1, N):
            if S[v - 1] == "L":
                l, r = l + 1, 0
            else:
                l, r = 0, r + 1
            left[v] += r
            right[v] += l
        l = r = 0  # 後に続く L、R の個数
        for v in range(N - 2, -1, -1):
            if S[v] == "L":
                l, r = l + 1, 0
            else:
                l, r = 0, r + 1
            left[v] += l
            right[v] += r
        change = [0] * (N + 1)
        for x, y in zip(left, right):
            change[x] += 1
            change[N - y] -= 1
        print(*list(accumulate(change))[:N])


main()
```

計算量：O(N)

## 間違えやすいところ

- 向きが変わった先の数は、左右どちらにも行けるので、数えません。

## 覚えておきたいこと

「前後の条件だけ」の並べ方で、1つの数の入れる場所は、**必ず前にある個数と、必ず後ろにある個数**で決まる。
