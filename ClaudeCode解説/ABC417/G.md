# ABC417 G - Binary Cat

[問題ページ](https://atcoder.jp/contests/abc417/tasks/abc417_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重い方の子へ、まとめて飛ぶ**

## 問題の要約

`S_0 = "0"`、`S_1 = "1"` です。Q 回、「S_L と S_R をつなげて新しい文字列 S_{i+1} を作り、その X 文字目を答える」ことを行ってください。

- Q ≤ 5×10^5、X ≤ 10^18

## 考え方

文字列は、とても長くなるので、本当には作れません。`(左の番号, 右の番号, 長さ)` だけを覚えます。

X 文字目を探すには、「左の長さ以下なら左へ、そうでなければ左の長さを引いて右へ」とくり返します。でも、深さが 50万になることがあり、そのままでは間に合いません。

### 重い方の子

文字列ごとに、長い方の子を「**重い子**」とします。軽い子へ進むと、長さが半分以下になるので、軽い子へ進むのは約 60 回以下です。問題は、重い子が続くときです。

重い子を「親」と考えると、全体が木になります。「重い子へ 2^k 回進んだとき、どの文字列になり、元の文字列の何文字目から始まるか」を覚えておけば、X 文字目がその中にあるかどうかをすぐに調べられ、**ダブリング**で飛べます。

全部の k を覚えると場所を使うので、頂点ごとに「飛び先」を1つだけ持つ方法（ジャンプポインタ）を使います。飛び先の選び方をうまく決めると、O(log) 回で、好きな所まで行けます。

- 飛び先の中に X 文字目があれば、飛ぶ
- なければ、重い子へ1つ進む。重い子の中にもなければ、軽い子へ進む

長さは 10^18 より大きくなったら、`2×10^18` で止めておきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
0 1 2
1 2 3
2 3 4
3 4 1
```

出力
```text
1
1
0
1
```

S_2 = 01、S_3 = 101、S_4 = 01101、S_5 = 10101101 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    Q = data[0]
    TOP = 2 * 10**18
    n = Q + 2
    length = [1] * n
    light = [0] * n  # 軽い子
    light_at = [0] * n  # 軽い子が始まる場所
    heavy = [0] * n  # 重い子
    heavy_at = [0] * n
    jump = [0] * n  # 飛び先
    jump_at = [0] * n
    depth = [0] * n
    heavy[1] = jump[1] = 1
    out = []
    for i in range(2, n):
        a, b, x = data[3 * i - 5], data[3 * i - 4], data[3 * i - 3] - 1
        la, lb = length[a], length[b]
        total = la + lb
        if total > TOP:
            total = TOP
        length[i] = total
        if la >= lb:
            h, at = a, 0
            light[i], light_at[i] = b, la
        else:
            h, at = b, la
            light[i], light_at[i] = a, 0
        heavy[i] = h
        heavy_at[i] = at
        depth[i] = depth[h] + 1
        # 飛び先を決める
        j = jump[h]
        if depth[h] - depth[j] == depth[j] - depth[jump[j]]:
            jump[i] = jump[j]
            s = at + jump_at[h] + jump_at[j]
        else:
            jump[i] = h
            s = at
        jump_at[i] = s if s < TOP else TOP
        # x 文字目を探す
        v = i
        while v > 1:
            s = x - jump_at[v]
            if 0 <= s < length[jump[v]]:
                x = s
                v = jump[v]
                continue
            s = x - heavy_at[v]
            if 0 <= s < length[heavy[v]]:
                x = s
                v = heavy[v]
            else:
                x -= light_at[v]
                v = light[v]
        out.append(v)
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log Q log X)（実際は、もっと少ない）

## 間違えやすいところ

- 長さは 2^500000 くらいになることもあるので、大きくなったら止めます。

## 覚えておきたいこと

「つなげた文字列の X 文字目」は、**重い方の子へまとめて飛ぶ**。軽い方へ進む回数は log 回。
