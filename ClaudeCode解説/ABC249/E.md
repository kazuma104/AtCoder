# ABC249 E - RLE

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：元の長さと、変えた後の長さのDP**

## 問題の要約

文字列を `aaabb → a3b2` のように「文字と個数」で表します。長さ N の英小文字の文字列のうち、表した後の方が**短くなる**ものは何個ありますか（P で割った余り）。

- N ≤ 3000

## 考え方

`dp[j][i]` = 元の長さが i、表した後の長さが j の文字列の数、とします。

最後に、同じ文字が l 個続く部分を付けると、

- 元の長さは l 増える
- 表した後の長さは `1 + (l の桁数)` 増える
- 文字は、1つ前と違う25通り（最初だけ26通り）

### 桁数ごとにまとめる

l は 1〜9、10〜99、100〜999、1000〜 と、桁数ごとに範囲で考えます。

```
dp[j][i] = 25 × Σ_(桁数 d) (dp[j−1−d][i−l] を、d 桁の l 全部で合計)
```

範囲の合計は**累積和**で求まるので、1つの j について numpy でまとめて計算できます。

最初の文字だけ26通りなのは、最後に全体に `26 ÷ 25` を掛けて直します。

## 小さい例で確認

入力
```text
3 998244353
```

出力
```text
26
```

"aaa" のように全部同じもの（→ a3）だけが短くなります。

## コード

```python
import numpy as np

N, P = map(int, input().split())
# total[j][i+1] = dp[j][0] + ... + dp[j][i]
total = np.zeros((N + 1, N + 2), dtype=np.int64)
total[0, 1:] = 1  # 空の文字列
ans = 0
for j in range(2, N):
    dp = np.zeros(N + 1, dtype=np.int64)
    for d in range(1, 5):  # 個数の桁数
        k = j - 1 - d
        if k < 0:
            break
        low, high = 10**(d - 1), 10**d - 1
        # i - l が i-high 〜 i-low の範囲の合計
        if low <= N:
            dp[low:] += total[k, 1:N + 2 - low]
        if high + 1 <= N:
            dp[high + 1:] -= total[k, 1:N + 1 - high]
    dp = dp % P * 25 % P
    total[j, 1:] = np.cumsum(dp) % P
    ans += int(dp[N])
print(ans * 26 * pow(25, P - 2, P) % P)
```

計算量：O(N² × 4)

## 間違えやすいところ

- 表した後の長さが N と同じものは、「短い」に入りません。

## 覚えておきたいこと

続く部分を1つずつ付ける DP では、**桁数で範囲を分けて累積和**を使う。
