# ABC095 D - Static Sushi

[問題ページ](https://atcoder.jp/contests/abc095/tasks/arc096_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両側の累積和**

## 問題の要約

円形のカウンター（1周 C m）に寿司が N 個あり、位置と栄養が分かっています。1m 歩くと1消費します。好きな所で店を出られるとき、「栄養 − 消費」の最大値を求めてください。

- N ≤ 10^5

## 考え方

### 動き方は4種類

1. 時計回りだけ
2. 反時計回りだけ
3. 時計回りに行き、スタートに戻って反時計回り
4. 反時計回りに行き、スタートに戻って時計回り

向きを2回以上変える意味はありません。3 と 4 では、最初に進む側の道を往復するので、**2倍の距離**を消費します。

### 計算

時計回りに i 個目まで食べたときの「栄養 − 片道の消費」の最大を `one`、「栄養 − 往復の消費」の最大を `round_trip` とし、i ごとに記録します。

反時計回りも、位置を `C − x` にして逆順にすれば、同じ関数で計算できます。

時計回りで i 個まで、反時計回りで残りの N−i 個までと分けると、同じ寿司を2回食べることはありません。全部の i で、次の大きい方を調べます。

```
時計回り往復[i] + 反時計回り片道[N−i]
時計回り片道[i] + 反時計回り往復[N−i]
```

どちらも「i 個以下」の最大を記録し、0（食べない）を含めておくので、1 と 2 の場合も入っています。

## 小さい例で確認

入力
```text
2 20
2 30
17 25
```

出力
```text
48
```

時計回りに2mで30、往復4m。反対に3mで25です。30+25−4−3 = 48 です。

## コード

```python
import sys
input = sys.stdin.readline

N, C = map(int, input().split())
sushi = [tuple(map(int, input().split())) for _ in range(N)]


def best(items):
    # one[i] = i 個目まで行くときの、片道の最大（round_trip は往復）
    one, round_trip = [0], [0]
    calories = 0
    for x, v in items:
        calories += v
        one.append(max(one[-1], calories - x))
        round_trip.append(max(round_trip[-1], calories - 2 * x))
    return one, round_trip


one_a, round_a = best(sushi)
one_b, round_b = best([(C - x, v) for x, v in reversed(sushi)])

ans = 0
for i in range(N + 1):
    ans = max(ans, round_a[i] + one_b[N - i], one_a[i] + round_b[N - i])
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 何も食べずに出てもよいので、答えは 0 以上です。

## 覚えておきたいこと

円は**両側からの記録**に分け、境目を全部試す。
