# ABC200 E - Patisserie ABC 2

[問題ページ](https://atcoder.jp/contests/abc200/tasks/abc200_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順に絞り込む**

## 問題の要約

(i, j, k)（それぞれ 1〜N）を、合計の小さい順、同じなら i の小さい順、それも同じなら j の小さい順に並べます。K 番目を答えてください。

- N ≤ 10^6

## 考え方

上から順に絞り込みます。

### 1. 合計 s を決める

合計が s になる組の数 f(s) を計算し、K から引いていきます。K ≤ f(s) になったら、そこが答えの合計です。

f(s) は**包除原理**で計算します。「1以上」だけの条件なら `C(s−1, 2)` 通りです。1つが N を超えるものは、N を引いて考えると `C(s−N−1, 2)` 通りで、それが3か所あります。引きすぎた分は足します。

```
f(s) = C(s−1, 2) − 3 × C(s−N−1, 2) + 3 × C(s−2N−1, 2)
```

### 2. i を決める

i を決めると、j + k = s − i = t です。j の範囲は `max(1, t − N)` 〜 `min(N, t − 1)` なので、個数がすぐ分かります。同じように K から引いていきます。

### 3. j と k

残った K から、j は範囲の K 番目、k は残りです。

## 小さい例で確認

入力
```text
2 5
```

出力
```text
1 2 2
```

(1,1,1), (1,1,2), (1,2,1), (2,1,1), (1,2,2) の順です。

## コード

```python
N, K = map(int, input().split())


def choose2(n):
    return n * (n - 1) // 2 if n >= 2 else 0


def find():
    k = K
    for s in range(3, 3 * N + 1):
        ways = choose2(s - 1) - 3 * choose2(s - N - 1) + 3 * choose2(s - 2 * N - 1)
        if k > ways:
            k -= ways
            continue
        for i in range(1, N + 1):
            t = s - i  # j + k の合計
            low, high = max(1, t - N), min(N, t - 1)
            if low > high:
                continue
            if k > high - low + 1:
                k -= high - low + 1
                continue
            j = low + k - 1
            return i, j, t - j


print(*find())
```

計算量：O(N)

## 間違えやすいところ

- 合計だけを決めた後は、合計が違うものに戻ることはありません。

## 覚えておきたいこと

「K 番目」は、**大きな条件から順に個数を数えて**絞り込む。
