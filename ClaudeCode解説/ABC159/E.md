# ABC159 E - Dividing Chocolate

[問題ページ](https://atcoder.jp/contests/abc159/tasks/abc159_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：横の切り方を全部試す**

## 問題の要約

H×W のチョコレートを、端から端まで割る操作で分けます。どのかたまりにも、ホワイトチョコが K マス以下になる最小の操作の回数を求めてください。

- H ≤ 10、W ≤ 1000

## 考え方

H が小さいので、**横の切り方**を `2^(H−1)` = 最大512通り、全部試します。

横の切り方を決めたら、縦の切り方は、左の列から順に**できるだけ切らない**方法が最善です。列を加えて、どれかのかたまりが K を超えるなら、その直前で切ります。

1列だけで K を超えるときは、その横の切り方では不可能です。

かたまりごとの1列の白の個数は、縦の累積和ですぐに求まるようにしておきます。

## 小さい例で確認

入力
```text
2 4 1
1010
0110
```

出力
```text
2
```

横に1回切り、3列目の前で縦に1回切ると、どのかたまりも白は1個以下です。

## コード

```python
H, W, K = map(int, input().split())
S = [input() for _ in range(H)]

# total[i][j] = j 列目の、上から i 行分の白の個数
total = [[0] * W]
for row in S:
    total.append([t + (c == "1") for t, c in zip(total[-1], row)])

best = H + W
for cut in range(1 << (H - 1)):
    lines = [0] + [i + 1 for i in range(H - 1) if cut >> i & 1] + [H]
    groups = [[b - a for a, b in zip(total[top], total[bottom])] for top, bottom in zip(lines, lines[1:])]
    cuts = len(groups) - 1
    now = [0] * len(groups)
    for column in zip(*groups):
        new = [a + b for a, b in zip(now, column)]
        if max(new) > K:  # この列の前で切る
            cuts += 1
            new = list(column)
            if max(new) > K:  # 1列だけでも超える
                cuts = H + W
                break
        now = new
    best = min(best, cuts)
print(best)
```

計算量：O(2^H × HW)

## 間違えやすいところ

- 縦と横を両方とも全部試すと、2^999 通りになってしまいます。

## 覚えておきたいこと

小さい方の向きだけ**全部試し**、大きい方は**貪欲**に決める。
