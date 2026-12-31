# ABC380 F - Exchange Game

[問題ページ](https://atcoder.jp/contests/abc380/tasks/abc380_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：手札と場のカードの分かれ方を、全部調べる**

## 問題の要約

高橋さんが N 枚、青木さんが M 枚のカードを持ち、場に L 枚あります。交互に、手札を1枚場に出し、出した数より小さい場のカードを1枚もらうことができます（もらわなくてもよい）。カードを出せなくなった方が負けです。どちらが勝ちますか。

- N + M + L ≤ 12

## 考え方

カードは 12 枚以下で、それぞれ「自分の手札・相手の手札・場」のどれかにあります。だから、状態は `3^12` = 約53万通り以下です。

`win(自分の手札, 相手の手札)` = 今の番の人が勝てるか、を**メモ化再帰**で求めます。手札は、カードの集合を**ビット**で表します。残りは場にあります。

今の番の人は、カード i を出して、

- 何ももらわない
- 場にある、i より小さいカード j をもらう

のどれかができます。その後、相手の番で相手が負けるなら、勝ちです。

カードを数の小さい順に並べておくと、「i より小さいカードの集合」も、ビットで簡単に作れます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1 1 2
2
4
1 3
```

出力
```text
Aoki
```

公式の例と同じです。

## コード

```python
import sys
sys.setrecursionlimit(10**6)


def main():
    N, M, L = map(int, input().split())
    cards = []
    for who, n in enumerate((N, M, L)):
        cards += [(x, who) for x in map(int, input().split())]
    cards.sort()
    T = N + M + L
    full = (1 << T) - 1
    hands = [0, 0, 0]
    for i, (x, who) in enumerate(cards):
        hands[who] |= 1 << i
    # smaller[i] = i より小さいカードの集合
    smaller = [sum(1 << j for j in range(T) if cards[j][0] < cards[i][0]) for i in range(T)]
    memo = {}

    def win(me, you):
        key = me << T | you
        if key in memo:
            return memo[key]
        field = full ^ me ^ you
        result = False
        rest = me
        while rest and not result:
            low = rest & -rest
            rest ^= low
            after = me ^ low
            if not win(you, after):  # もらわない
                result = True
                break
            get = field & smaller[low.bit_length() - 1]
            while get:
                j = get & -get
                get ^= j
                if not win(you, after | j):
                    result = True
                    break
        memo[key] = result
        return result

    print("Takahashi" if win(hands[0], hands[1]) else "Aoki")


main()
```

計算量：O(3^T × T²)

## 間違えやすいところ

- 同じ数のカードはもらえません（「小さい」ものだけ）。

## 覚えておきたいこと

カードの置き場所が3通りなら、状態は **3^枚数**。小さければ、全部メモして勝ち負けを決める。
