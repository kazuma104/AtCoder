# ABC410 E - Battles in a Row

[問題ページ](https://atcoder.jp/contests/abc410/tasks/abc410_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りの体力ごとに、残せる魔力の最大を持つ**

## 問題の要約

体力 H、魔力 M で、N 体のモンスターと順に戦います。i 体目は、体力 A_i を使うか、魔力 B_i を使って倒します。最大で何体倒せますか。

- N, H, M ≤ 3000

## 考え方

「体力と魔力の両方」を状態にすると、`3000 × 3000 × 3000` で多すぎます。

体力の残りが同じなら、魔力は**多く残っているほどよい**です。だから、

`dp[h]` = 体力の残りが h のときの、魔力の残りの最大（できなければマイナス）

だけを持てばよいです。モンスター1体ごとに、

```
新しい dp[h] = max( dp[h + A] , dp[h] − B )
```

どの h でもマイナスになったら、そこで終わりです。numpy で配列ごと計算します。

## 小さい例で確認

入力
```text
4 10 14
5 8
5 6
7 9
9 9
```

出力
```text
3
```

体力で1体目、魔力で2体目…と使い分けて、3体倒せます。

## コード

```python
import numpy as np

N, H, M = map(int, input().split())
dp = np.full(H + 1, -1, dtype=np.int64)
dp[H] = M
ans = N
for i in range(N):
    a, b = map(int, input().split())
    new = dp - b
    if a <= H:
        new[:H + 1 - a] = np.maximum(new[:H + 1 - a], dp[a:])
    new[new < 0] = -1
    dp = new
    if dp.max() < 0:
        ans = i
        break
print(ans)
```

計算量：O(NH)

## 間違えやすいところ

- 魔力 0 は「できる」、マイナスは「できない」です。

## 覚えておきたいこと

2つの残りがある DP は、**片方を番号、もう片方を値（最大）**にする。
