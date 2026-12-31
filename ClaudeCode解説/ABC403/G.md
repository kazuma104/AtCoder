# ABC403 G - Odd Position Sum Query

[問題ページ](https://atcoder.jp/contests/abc403/tasks/abc403_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：奇数番目と偶数番目の合計を、セグメント木でつなぐ**

## 問題の要約

空の数列に、数を1つずつ加えます。加えるたびに、小さい順に並べたときの、奇数番目の数の合計を答えてください。加える数は、前の答えを使って決まります（先に全部は分かりません）。

- Q ≤ 3×10^5、値 ≤ 10^9

## 考え方

値の範囲 `0 〜 2^30 − 1` の上の**セグメント木**を考えます。区間ごとに、その範囲の値について、

- `count` = 個数の偶奇
- `odd` = 小さい順に並べたときの、奇数番目の合計
- `even` = 偶数番目の合計

を持ちます。左と右の区間を合わせるとき、左の個数が偶数なら、右の奇数番目はそのまま奇数番目です。左の個数が奇数なら、右の奇数番目と偶数番目が**入れかわります**。

```
odd = 左.odd + （左が偶数個なら 右.odd、奇数個なら 右.even）
```

答えは、全体の odd です。

値の範囲が広いので、全部の頂点は作れません。必要になった所だけ、**その場で頂点を作ります**（動的セグメント木）。1回に作るのは 30 個以下です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
1
0
1
2
3
```

出力
```text
2
2
6
6
16
```

加わる数は、順に 2, 3, 4, 9, 10 です。最後は 2 + 4 + 10 = 16 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    left, right = [0, 0], [0, 0]  # 0 番目の頂点は「空」、1 番目が根
    count, odd, even = [0, 0], [0, 0], [0, 0]
    z = 0
    out = []
    for y in data[1:]:
        x = (y + z) % 10**9 + 1
        v = 1
        path = []
        for b in range(29, -1, -1):  # 上の桁から順に下りる
            path.append(v)
            side = right if x >> b & 1 else left
            u = side[v]
            if u == 0:
                u = len(count)
                side[v] = u
                left.append(0)
                right.append(0)
                count.append(0)
                odd.append(0)
                even.append(0)
            v = u
        if count[v]:
            even[v] += x
        else:
            odd[v] += x
        count[v] ^= 1
        for v in reversed(path):
            a, b = left[v], right[v]
            count[v] = count[a] ^ count[b]
            if count[a]:
                odd[v] = odd[a] + even[b]
                even[v] = even[a] + odd[b]
            else:
                odd[v] = odd[a] + odd[b]
                even[v] = even[a] + even[b]
        z = odd[1]
        out.append(z)
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log(値の最大))

## 間違えやすいところ

- 同じ値が2回以上入ることもあります。一番下の頂点でも、奇数番目と偶数番目を分けます。

## 覚えておきたいこと

「並べたときの奇数番目」は、**左の個数の偶奇で、右の役割が入れかわる**セグメント木。
