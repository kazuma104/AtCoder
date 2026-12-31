# ABC222 C - Swiss-System Tournament

[問題ページ](https://atcoder.jp/contests/abc222/tasks/abc222_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：書いてある通りに進める**

## 問題の要約

2N 人でじゃんけん大会をします。毎回、勝った数の多い順（同じなら番号の小さい順）に並び、1位と2位、3位と4位、…が対戦します。M 回の後の順位を答えてください。

- N ≤ 50、M ≤ 100

## 考え方

1回ごとに、順位の順に並べて、2人ずつ対戦させます。

並べ替えを簡単にするため、「**−勝った数, 番号**」の組で持ちます。勝った数が多いほど小さくなるので、普通の並べ替えで順位の順になります。

じゃんけんで勝つ組は (G, C), (C, P), (P, G) の3つです。

## 小さい例で確認

入力
```text
1 2
GP
CP
```

出力
```text
1
2
```

1回目は1番の勝ち、2回目は引き分けです。

## コード

```python
N, M = map(int, input().split())
hands = [input() for _ in range(2 * N)]
players = [[0, i] for i in range(2 * N)]  # [-勝った数, 番号]
win = {("G", "C"), ("C", "P"), ("P", "G")}
for j in range(M):
    players.sort()
    for k in range(0, 2 * N, 2):
        a, b = players[k], players[k + 1]
        x, y = hands[a[1]][j], hands[b[1]][j]
        if (x, y) in win:
            a[0] -= 1
        elif (y, x) in win:
            b[0] -= 1
players.sort()
for _, i in players:
    print(i + 1)
```

計算量：O(M × N log N)

## 間違えやすいところ

- 最後の対戦の後にも、もう一度並べ替えます。

## 覚えておきたいこと

「多い順、同じなら番号順」は、**マイナスにして組で並べ替える**。
