# ABC489 F - Koch Curve

[問題ページ](https://atcoder.jp/contests/abc489/tasks/abc489_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：6つの向きに何回進むかだけを数える**

## 問題の要約

文字列 S の中の F を、K 回くり返し S に置きかえた長い文字列の、先頭 W 文字を T とします。F は 1 進む、L は左へ 60°、R は右へ 60° 回ることを表します。T から F をいくつか消し、最後に原点にいるようにします。消す F の個数の最小を求めてください。

- |S| ≤ 100、K ≤ 100、W ≤ 10^18

## 考え方

### 必要な情報

F を消しても、向きは変わりません。最後の場所は、「6つの向きに、それぞれ何回進むか」だけで決まります。

### 長い文字列を数える

段階 i の文字列 T_i について、「長さ」「向きごとの F の個数」「全部で何回回るか」を、小さい i から順に計算できます。

先頭 W 文字は、上の段階から順に見ます。S の文字を順に読み、F（= 1 つ下の段階の文字列）が残りの文字数に全部入れば、まとめて足します。入らなければ、その F の中へ**下りて**いきます。

### 残せる F の最大

向き d（0〜5）の F が c_d 個あります。残す個数を x_d とします。向き d と d + 3 は反対なので、差 `y_d = x_d − x_{d+3}`（d = 0, 1, 2）だけが大事です。向き 0, 1, 2 の間には `（向き1） = （向き0） + （向き2）` という関係があるので、原点にもどる条件は、

```
y_0 = y_2 = t、 y_1 = −t
```

です。t を決めると、向かい合う 2 つ（個数 p, q、差 t）で残せる最大は `min(2p − t, 2q + t)` です。

これは、t についての山の形です。3 つの合計も山の形で、折れる点は `t = p − q` の 3 か所だけです。だから、**折れる点と、t の範囲のはし**だけを調べれば、最大が分かります。

## 小さい例で確認

入力
```text
FLFLLF
0
1
```

出力
```text
1
```

T は F だけなので、消すしかありません。

## コード

```python
def main():
    data = open(0).read().split()
    S, K, W = data[0], int(data[1]), int(data[2])
    # 段階ごとの（長さ、向きごとの F の個数、回転）
    levels = [(1, [1, 0, 0, 0, 0, 0], 0)]
    for _ in range(K):
        size, count, turn = levels[-1]
        n, c, d = 0, [0] * 6, 0
        for x in S:
            if x == "F":
                n += size
                for i in range(6):
                    c[(d + i) % 6] += count[i]
                d = (d + turn) % 6
            else:
                n += 1
                d = (d + (1 if x == "L" else 5)) % 6
        levels.append((n, c, d))

    total = [0] * 6
    d = 0
    k = K
    while W:
        size, count, turn = levels[k]
        if size <= W:  # 全部入る（一番上がちょうどのとき）
            for i in range(6):
                total[(d + i) % 6] += count[i]
            break
        k -= 1
        size, count, turn = levels[k]
        for x in S:
            if W == 0:
                break
            if x != "F":
                W -= 1
                d = (d + (1 if x == "L" else 5)) % 6
            elif size <= W:
                W -= size
                for i in range(6):
                    total[(d + i) % 6] += count[i]
                d = (d + turn) % 6
            else:
                break  # この F の中へ下りる

    # 向かい合う 3 組を、どれも「差が t」になるようにそろえる
    pairs = [(total[0], total[3]), (total[4], total[1]), (total[2], total[5])]
    low = max(-q for p, q in pairs)
    high = min(p for p, q in pairs)
    best = 0
    for t in [low, high] + [p - q for p, q in pairs]:
        t = min(max(t, low), high)
        best = max(best, sum(min(2 * p - t, 2 * q + t) for p, q in pairs))
    print(sum(total) - best)


main()
```

計算量：O(K |S|)

## 間違えやすいところ

- 60° ずつの 3 つの向きは、独立ではありません。

## 覚えておきたいこと

くり返しで作る長い文字列は、**段階ごとの合計**を持って、先頭から切り取る。最後の場所は、向きごとの個数だけで決まる。
