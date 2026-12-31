# ABC302 B - Find snuke

[問題ページ](https://atcoder.jp/contests/abc302/tasks/abc302_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：8方向を全部試す**

## 問題の要約

H×W の文字のマス目に、`snuke` が縦・横・ななめのどれかにまっすぐ並ぶ場所が 1 つだけあります。その 5 つのマスの場所を、s, n, u, k, e の順に出力してください。

- H, W ≤ 100

## 考え方

始まりのマス 1 万個 × 8 方向 × 5 文字で、40 万回です。全部調べます。

方向は (−1, 0, 1) を 2 つ組み合わせ、(0, 0) を除きます。マス目の外に出ないかも確かめます。

## 小さい例で確認

入力
```text
5 5
sabcd
anefg
abucd
abckd
abcde
```

出力
```text
1 1
2 2
3 3
4 4
5 5
```

左上から右下へ、ななめに並んでいます。

## コード

```python
H, W = map(int, input().split())
S = [input() for _ in range(H)]
T = "snuke"
for i in range(H):
    for j in range(W):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                P = [(i + dx * k, j + dy * k) for k in range(5)]
                if all(0 <= x < H and 0 <= y < W and S[x][y] == T[k]
                       for k, (x, y) in enumerate(P)):
                    for x, y in P:
                        print(x + 1, y + 1)
```

計算量：O(HW × 8 × 5)

## 間違えやすいところ

- マイナスの番号は、Python では後ろから数えることになるので、範囲を必ず調べます。

## 覚えておきたいこと

8 方向は、**dx と dy の 2 重の繰り返し**。
