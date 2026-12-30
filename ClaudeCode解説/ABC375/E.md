# ABC375 E - 3 Team Division

[問題ページ](https://atcoder.jp/contests/abc375/tasks/abc375_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つのチームの強さを状態にする**

## 問題の要約

N 人が3つのチームに分かれています。何人かがチームを変えて、3チームの強さの合計を全部同じにしたいです。変える人数の最小を求めてください（できなければ −1）。

- N ≤ 100、強さの合計 ≤ 1500

## 考え方

合計が 3 で割り切れなければできません。割り切れるとき、1チームの目標は `X = 合計 ÷ 3 ≤ 500` です。

1人ずつ、どのチームに入れるかを決めていきます。

`dp[x][y]` = チーム 1 の強さが x、チーム 2 の強さが y のときの、変えた人数の最小

チーム 3 の強さは、全体から引けば分かるので、持たなくてよいです。人 i を元のチームに入れるなら +0、別のチームなら +1 です。

x も y も X 以下だけを考えればよいので、`100 × 501 × 501` = 2500万回です。numpy で表をずらして計算します。

## 小さい例で確認

入力
```text
6
1 2
2 5
1 5
3 3
1 3
3 6
```

出力
```text
2
```

目標は 8 です。チーム 1 の 2 の人をチーム 3 へ、チーム 3 の 3 の人をチーム 2 へ移すと、5+3, 5+3, 6+2 になります。

## コード

```python
import numpy as np

N = int(input())
people = [tuple(map(int, input().split())) for _ in range(N)]
total = sum(b for a, b in people)
if total % 3 != 0:
    print(-1)
else:
    X = total // 3
    INF = 1000
    dp = np.full((X + 1, X + 1), INF, dtype=np.int64)
    dp[0, 0] = 0
    for a, b in people:
        new = dp + (a != 3)  # チーム 3 に入れる
        if b <= X:
            np.minimum(new[b:], dp[:X + 1 - b] + (a != 1), out=new[b:])
            np.minimum(new[:, b:], dp[:, :X + 1 - b] + (a != 2), out=new[:, b:])
        dp = new
    print(dp[X, X] if dp[X, X] < INF else -1)
```

計算量：O(N × 強さの合計²)

## 間違えやすいところ

- できない状態の大きな値にも +1 がくり返されるので、判定は「INF 以上」で行います。

## 覚えておきたいこと

3つに分ける DP は、**2つ分の合計**を持てば、残りは決まる。
