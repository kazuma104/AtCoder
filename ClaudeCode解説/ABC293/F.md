# ABC293 F - Zero or One

[問題ページ](https://atcoder.jp/contests/abc293/tasks/abc293_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁数を決めると、候補は1つだけ**

## 問題の要約

N を b 進法で表すと、全部の桁が 0 か 1 になるような、2以上の整数 b の個数を求めてください（T 個の N に答える）。

- T ≤ 1000、N ≤ 10^18

## 考え方

b 進法で一番上の桁が `b^k` の桁だとします。全部の桁が 0 か 1 なら、

```
b^k ≤ N ≤ b^k + b^(k−1) + … + 1 < (b + 1)^k   （k ≥ 2 のとき）
```

です。だから、b は「**N の k 乗根（切り捨て）**」の1つしかありません。

k は 1 から 59 まで（`2^60 > 10^18`）なので、候補は多くても59個です。それぞれの候補 b で、実際に桁を調べます。

k = 1 のときは、`N = b` か `N = b + 1` なので、b = N と b = N − 1 です。

k 乗根は、小数で計算してから、整数で確かめて直します。

## 小さい例で確認

入力
```text
2
4
12
```

出力
```text
3
4
```

4 は 2進法で 100、3進法で 11、4進法で 10 です。

## コード

```python
def root(n, k):  # n の k 乗根（切り捨て）
    b = int(round(n ** (1 / k)))
    while b**k > n:
        b -= 1
    while (b + 1) ** k <= n:
        b += 1
    return b


for _ in range(int(input())):
    N = int(input())
    candidates = {N, N - 1}
    for k in range(2, 60):
        candidates.add(root(N, k))
    count = 0
    for b in candidates:
        if b < 2:
            continue
        x = N
        while x % b <= 1 and x > 0:
            x //= b
        if x == 0:
            count += 1
    print(count)
```

計算量：O(log² N)（1つの場合につき）

## 間違えやすいところ

- N = 2 のとき N − 1 = 1 は、2以上でないので数えません。

## 覚えておきたいこと

「b 進法で〜」は、**桁数を決めて b の範囲をしぼる**。大きい b では桁が少ない。
