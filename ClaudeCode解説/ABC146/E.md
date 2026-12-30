# ABC146 E - Rem of Sum is Num

[問題ページ](https://atcoder.jp/contests/abc146/tasks/abc146_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式を変形して辞書で数える**

## 問題の要約

正の整数の列で、「合計を K で割った余り = 個数」となる連続する部分は何個ありますか。

- N ≤ 2×10^5、K ≤ 10^9

## 考え方

### 式の変形

累積和を S とします。l+1 番目から r 番目までの条件は、

```
S_r − S_l を K で割った余り = r − l
```

r と l を分けると、

```
(S_r − r) を K で割った余り = (S_l − l) を K で割った余り
```

つまり、`S_i − i` の余りが同じ組を数えればよいのです。

### 個数の条件

余りは K より小さいので、個数 `r − l` も **K より小さく**なければいけません。r から見て、直前の K−1 個の l だけが対象です。

辞書で個数を数えながら、遠くなった l を辞書から減らしていきます。

## 小さい例で確認

入力
```text
3 3
1 2 1
```

出力
```text
2
```

1番目の [1] と3番目の [1] の2個です。[2] は余り 2、[1,2] と [2,1] は余り 0、[1,2,1] は余り 1 で、個数と合いません。

## コード

```python
from collections import defaultdict

N, K = map(int, input().split())
A = list(map(int, input().split()))

keys = [0]  # (S_i − i) を K で割った余り
total = 0
for i, a in enumerate(A, start=1):
    total += a
    keys.append((total - i) % K)

count = defaultdict(int)
ans = 0
for r in range(N + 1):
    if r >= K:  # 個数が K 以上になる l を外す
        count[keys[r - K]] -= 1
    ans += count[keys[r]]
    count[keys[r]] += 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- `r − l < K` の条件を忘れると、多く数えてしまいます。K = 1 のときは必ず 0 個です。

## 覚えておきたいこと

条件の式を、**r だけの式 = l だけの式**に変形する。
