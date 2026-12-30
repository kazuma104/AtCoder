# ABC336 E - Digit Sum Divisible

[問題ページ](https://atcoder.jp/contests/abc336/tasks/abc336_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁の合計を先に決める桁 DP**

## 問題の要約

「自分の桁の合計で割り切れる」正の整数のうち、N 以下のものは何個ありますか。

- N ≤ 10^14

## 考え方

桁の合計は、多くても `9 × 15` = 135 くらいです。そこで、**桁の合計 s を先に決めて**、「桁の合計がちょうど s で、s で割り切れる数」を、s ごとに数えます。

上の桁から決めていく**桁 DP** で、状態は、

- 今までの桁の合計（s 以下）
- 今までの数を s で割った余り
- まだ N と同じ道をたどっているか

です。桁を c にすると、余り r は `(10r + c) % s` になります。

「N と同じ道」は1通りしかないので、数を直接持っておき、途中で N より小さい数字を選んだときだけ、表に1を足します。

表は `（桁の合計）×（余り）` で、numpy を使って計算します。余りの行き先が重なるので、`np.add.at` の代わりに、行き先の表を使った行列の掛け算の形で足します。

## 小さい例で確認

入力
```text
2024
```

出力
```text
409
```

公式の例と同じです。

## コード

```python
import numpy as np

digits = list(map(int, input()))
answer = 0
for s in range(1, 9 * len(digits) + 1):
    # dp[合計][余り] = もう N より小さいと決まっているものの個数
    dp = np.zeros((s + 1, s), dtype=np.int64)
    total = value = 0  # N と同じ道をたどっているもの
    r = np.arange(s)
    for d in digits:
        # 余りを 10 倍する（行き先が同じものは足し合わせる）
        move = np.zeros((s + 1, s), dtype=np.int64)
        target = r * 10 % s
        period = s // np.gcd(10, s)
        for start in range(0, s, period):  # この範囲の中では、行き先が全部違う
            move[:, target[start:start + period]] += dp[:, start:start + period]
        new = np.zeros((s + 1, s), dtype=np.int64)
        for c in range(min(9, s) + 1):
            new[c:, :] += np.roll(move[:s + 1 - c], c % s, axis=1)
        for c in range(d):  # ここで N より小さくなる
            if total + c <= s:
                new[total + c, (value * 10 + c) % s] += 1
        total += d
        value = value * 10 + d
        dp = new
    answer += int(dp[s, 0])
    if total == s and value % s == 0:
        answer += 1
print(answer)
```

計算量：O(（桁の合計の最大）³ × 桁数 × 10)

## 間違えやすいところ

- 桁の合計が s をこえるものは、表に入れません。

## 覚えておきたいこと

「桁の合計で割る」のように割る数が変わる問題は、**割る数を先に決めて**桁 DP。
