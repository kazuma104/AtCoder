# ABC366 F - Maximum Composition

[問題ページ](https://atcoder.jp/contests/abc366/tasks/abc366_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：使う順番は、くらべる式で決まる**

## 問題の要約

N 個の1次関数 `f_i(x) = A_i x + B_i` から K 個を選んで、好きな順番に、1 に次々と使います。最後の値の最大を求めてください。

- N ≤ 2×10^5、K ≤ 10

## 考え方

### 順番

2つの関数 f, g を続けて使うとき、

- g が先：`A_f (A_g x + B_g) + B_f = A_f A_g x + A_f B_g + B_f`
- f が先：`A_f A_g x + A_g B_f + B_g`

g が先の方がよいのは、`A_f B_g + B_f > A_g B_f + B_g`、つまり `B_g (A_f − 1) > B_f (A_g − 1)` のときです。これは、`B ÷ (A − 1)` が**大きい方を先に**使うということです（A = 1 なら無限大で、最初）。

x に関係なく順番が決まるので、K 個を選べば、使う順番は1通りです。

### 選び方

この順番に並べておいて、「使う・使わない」の DP をします。

`dp[k]` = 今までの関数から k 個を使ったときの、値の最大

A ≥ 1 なので、使う前の値が大きいほど、使った後の値も大きくなります。だから、最大だけを持てばよいです。

## 小さい例で確認

入力
```text
3 2
2 3
1 5
4 2
```

出力
```text
26
```

f_2 を先に使って 6、f_3 で 26 です。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
functions = [tuple(map(int, input().split())) for _ in range(N)]
functions.sort(key=lambda f: -f[1] / (f[0] - 1) if f[0] > 1 else -1000)
NONE = -1
dp = [1] + [NONE] * K
for a, b in functions:
    for k in range(K, 0, -1):
        if dp[k - 1] != NONE:
            x = dp[k - 1] * a + b
            if x > dp[k]:
                dp[k] = x
print(dp[K])
```

計算量：O(N log N + NK)

## 間違えやすいところ

- A = 1 のときに 0 で割らないようにします。B / (A − 1) は 50 以下なので、1000 を無限大の代わりにできます。

## 覚えておきたいこと

順番を決める問題は、**隣同士を入れかえたときの式**から、並べる基準を見つける。
