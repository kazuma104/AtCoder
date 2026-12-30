# ABC156 F - Modularness

[問題ページ](https://atcoder.jp/contests/abc156/tasks/abc156_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：余りが戻る回数を数える**

## 問題の要約

長さ k の列 d を繰り返し使って、`a_j = a_{j−1} + d` という列を作ります。質問 (n, x, m) ごとに、`(a_j を m で割った余り) < (a_{j+1} を m で割った余り)` となる j の個数を答えてください。

- k, q ≤ 5000、n ≤ 10^9

## 考え方

### 反対を数える

d をあらかじめ m で割った余りにしておきます。すると、1歩で増える量は 0 以上 m 未満です。余りが増えないのは、次の2つの場合だけです。

- **d の余りが 0**：余りは変わらない
- **m の倍数をまたいだ**：余りが小さくなる

### それぞれの回数

全部で `n − 1` 歩です。

- 0 の回数：1周の中の 0 の個数 × 周の数 + 半端な部分の個数
- またいだ回数：最後の値（余りにした d で計算した a）を m で割った商。最初は x の余りから始めるので、最初の商は 0

```
答え = (n − 1) − (0 の回数) − (またいだ回数)
```

質問ごとに O(k) の計算で、numpy を使えば十分速いです。

## 小さい例で確認

入力
```text
3 1
3 1 4
5 3 2
```

出力
```text
1
```

a は 3, 6, 7, 11, 14。2で割った余りは 1, 0, 1, 1, 0 で、増えるのは1回です。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

k, q = map(int, input().split())
D = np.array(input().split(), dtype=np.int64)
for _ in range(q):
    n, x, m = map(int, input().split())
    steps = n - 1
    loops, rest = divmod(steps, k)  # 何周と、半端な歩数
    d = D % m
    zero = loops * int((d == 0).sum()) + int((d[:rest] == 0).sum())
    last = x % m + loops * int(d.sum()) + int(d[:rest].sum())
    print(steps - zero - last // m)
```

計算量：O(qk)

## 間違えやすいところ

- d の余りが 0 のとき、`=` になるので数えません。

## 覚えておきたいこと

余りの列では、**「戻った回数」= 最後の値を割った商**。
