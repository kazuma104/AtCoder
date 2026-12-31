# ABC005 D - おいしいたこ焼きの焼き方

[問題ページ](https://atcoder.jp/contests/abc005/tasks/abc005_4) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：二次元累積和**

## 問題の要約

N×N のたこ焼き器の各マスに美味しさがあります。店員 k は、長方形の範囲で最大 P_k 個まで焼けます。店員ごとに、美味しさの合計の最大値を求めてください。

- N ≤ 50、店員は N² 人以下

## 考え方

### 長方形を全部試す

長方形は、上下の境目と左右の境目で決まります。N = 50 なら (50×51÷2)² = 約160万個なので、全部試せます。ただし、中身を毎回足していると間に合いません。

### 二次元累積和

`S[i][j]` を「左上から i 行 j 列分の合計」とします。すると、どの長方形の合計も4つの値から求まります。

```
合計 = S[下][右] − S[上][右] − S[下][左] + S[上][左]
```

上側と左側を引くと、左上の部分を**2回引いてしまう**ので、1回足し戻します。

### 店員ごとの答え

`best[面積]` に、その面積での最大の合計を記録します。店員は「ちょうど P 個」ではなく「P 個**まで**」焼けるので、小さい面積の答えも引き継ぎます。

```
best[a] = max(best[a], best[a-1])
```

こうすれば、店員ごとの答えは `best[P]` を見るだけです。

## 小さい例で確認

入力
```text
2
1 5
4 2
3
1
2
3
```

出力
```text
5
7
7
```

1個なら 5。2個なら右の列 5+2 = 7（上の行は 6、下の行も 6）。面積3の長方形は 2×2 に入らないので、3個の店員も2個の 7 が最大です。

## コード

```python
N = int(input())
D = [list(map(int, input().split())) for _ in range(N)]

# S[i][j] = 上から i 行、左から j 列の合計
S = [[0] * (N + 1) for _ in range(N + 1)]
for i in range(N):
    for j in range(N):
        S[i + 1][j + 1] = D[i][j] + S[i][j + 1] + S[i + 1][j] - S[i][j]

best = [0] * (N * N + 1)  # best[a] = a 個を焼くときの最大
for top in range(N):
    for bottom in range(top + 1, N + 1):
        for left in range(N):
            for right in range(left + 1, N + 1):
                area = (bottom - top) * (right - left)
                total = (S[bottom][right] - S[top][right]
                         - S[bottom][left] + S[top][left])
                if total > best[area]:
                    best[area] = total

# 「a 個まで」の最大に直す
for a in range(1, N * N + 1):
    best[a] = max(best[a], best[a - 1])

Q = int(input())
for _ in range(Q):
    print(best[int(input())])
```

計算量：O(N⁴ + Q)

## 間違えやすいところ

- 「ちょうど P 個」と勘違いすると、面積が P の長方形がない場合に答えが 0 になります。
- 累積和の表は1行1列多く作り、0番目を 0 にしておくと、端の特別扱いが不要になります。

## 覚えておきたいこと

長方形の合計を何度も求めるなら**二次元累積和**。
