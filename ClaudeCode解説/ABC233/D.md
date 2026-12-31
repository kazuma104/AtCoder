# ABC233 D - Count Interval

[問題ページ](https://atcoder.jp/contests/abc233/tasks/abc233_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和の差がK**

## 問題の要約

数列 A の続いた部分で、合計がちょうど K になるものは何個ですか。

- N ≤ 2×10^5

## 考え方

累積和を `S_0 = 0, S_1, ..., S_N` とすると、l 番目から r 番目までの合計は `S_r − S_{l−1}` です。

これが K になる ⇔ `S_{l−1} = S_r − K`

右端 r を順に進めながら、「今までに出てきた累積和の個数」を辞書で数えておけば、`S_r − K` の個数がすぐに分かります。

## 小さい例で確認

入力
```text
3 3
1 2 3
```

出力
```text
2
```

(1,2) と (3) です。

## コード

```python
N, K = map(int, input().split())
A = list(map(int, input().split()))
count = {0: 1}  # 今までの累積和の個数（S_0 = 0）
total = 0
ans = 0
for a in A:
    total += a
    ans += count.get(total - K, 0)
    count[total] = count.get(total, 0) + 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- K = 0 のときに空の部分を数えないよう、数えてから自分を加えます。

## 覚えておきたいこと

「区間の合計が K」は、**累積和の差**。辞書で相手を数える。
