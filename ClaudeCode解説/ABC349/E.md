# ABC349 E - Weighted Tic-Tac-Toe

[問題ページ](https://atcoder.jp/contests/abc349/tasks/abc349_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：盤面を全部調べるゲーム**

## 問題の要約

3×3 のマスに数が書いてあり、2人が交互にマスを取ります。縦・横・斜めの3つを先にそろえた人の勝ちで、そろわずに全部埋まったら、取った数の合計が大きい人の勝ちです。両方が最善をつくすとき、どちらが勝ちますか（数の合計は奇数）。

## 考え方

マスは9個しかないので、盤面は多くても `3^9` = 約2万通りです。全部調べられます。

**再帰**で、「今の番の人が勝てるか」を調べます。

1. 直前の人が3つそろえていたら、今の番の人の負け
2. 全部埋まっていたら、合計をくらべる
3. それ以外は、空いているマスを1つずつ取ってみて、相手の負けになる手が1つでもあれば勝ち

同じ盤面は何度も出てくるので、答えを覚えておきます。盤面は、「自分の取ったマス」と「相手の取ったマス」の、2つの9ビットの整数で表します。

## 小さい例で確認

入力
```text
0 0 0
0 1 0
0 0 0
```

出力
```text
Takahashi
```

先に真ん中を取ると、合計でも勝てます。

## コード

```python
from functools import lru_cache

A = []
for _ in range(3):
    A += map(int, input().split())
lines = [0b111, 0b111000, 0b111000000, 0b1001001, 0b10010010, 0b100100100, 0b100010001, 0b1010100]


def score(cells):
    return sum(A[i] for i in range(9) if cells >> i & 1)


@lru_cache(maxsize=None)
def win(me, you):  # me の番のとき、me が勝てるか
    if any(you & line == line for line in lines):
        return False
    if me | you == 511:
        return score(me) > score(you)
    for i in range(9):
        if not (me | you) >> i & 1:
            if not win(you, me | 1 << i):
                return True
    return False


print("Takahashi" if win(0, 0) else "Aoki")
```

計算量：O(3^9 × 9)

## 間違えやすいところ

- 3つそろったら、合計に関係なく、その時点で終わります。

## 覚えておきたいこと

盤面の数が少ないゲームは、**再帰 + 答えを覚える**で全部調べる。
