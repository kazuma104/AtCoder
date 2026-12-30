# ABC147 E - Balanced Path

[問題ページ](https://atcoder.jp/contests/abc147/tasks/abc147_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ビットセットのDP**

## 問題の要約

マスごとに2つの数 A, B があり、片方を赤、もう片方を青に塗ります。左上から右下へ、右か下に進むとき、「赤の合計 − 青の合計」の絶対値を最小にしてください。

- H, W ≤ 80、数は 80 以下

## 考え方

マスごとに、差は `+d` か `−d`（`d = |A − B|`）のどちらかです。

「マス (i, j) まで来たときに、**あり得る差の集合**」を求める DP を行います。差の大きさは最大でも `80 × 159` = 約 12700 です。

集合は、Python の大きな整数で持ちます。2進数の「中央 + v 桁目」が 1 なら、差 v があり得るという意味です。すると、`+d` は左シフト、`−d` は右シフトだけで、集合全体を一度に動かせます。

最後のマスで、中央に一番近い 1 の桁を探せば答えです。

## 小さい例で確認

入力
```text
2 2
1 2
3 4
3 4
2 1
```

出力
```text
0
```

差は 2, 2, 1, 3。右→下なら 2, 2, 3、下→右なら 2, 1, 3 で、2+1−3 = 0 にできます。

## コード

```python
H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
B = [list(map(int, input().split())) for _ in range(H)]

CENTER = 80 * (H + W)
dp = [[0] * W for _ in range(H)]
for i in range(H):
    for j in range(W):
        if i == 0 and j == 0:
            now = 1 << CENTER  # 差 0 だけ
        else:
            now = 0
            if i > 0:
                now |= dp[i - 1][j]
            if j > 0:
                now |= dp[i][j - 1]
        d = abs(A[i][j] - B[i][j])
        dp[i][j] = (now << d) | (now >> d)

last = dp[-1][-1]
v = 0
while not (last >> (CENTER + v) & 1 or last >> (CENTER - v) & 1):
    v += 1
print(v)
```

計算量：O(HW × (H + W) × 80 ÷ 64) ほど

## 間違えやすいところ

- 途中で差の小さい道だけを残すと、正しい答えになりません。後で打ち消せることがあるからです。

## 覚えておきたいこと

「あり得る値の集合」は、**大きな整数のビット**で持つと速い。
