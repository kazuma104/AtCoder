# ABC483 G - Qualification

[問題ページ](https://atcoder.jp/contests/abc483/tasks/abc483_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：追加で選ばれる人たちの、重なりの平均を考える**

## 問題の要約

N 人が2つのコンテスト A, B に出ました。選抜①は「A の上位 K 人、次に残りの中の B の上位 K 人」、選抜②は A と B を逆にしたものです。①で選ばれ、②で選ばれない人数を、順位の組 (P, Q) の全部 `(N!)²` 通りについて合計し、998244353 で割った余りを求めてください（テストケースは T 個、N の合計は 10^6 以下）。

- K ≤ N ÷ 2

## 考え方

A の上位 K 人の集まりを X、B の上位 K 人の集まりを Y とし、両方に入っている人数を m とします。

①では、X の後、B の順に選びます。B の上位 K 人のうち、まだ選ばれていない Y の残り K − m 人は、必ず入ります。さらに、**m 人**を、X にも Y にも入らない残りの人たち Z（`N − 2K + m` 人）から、B の順に選びます。

②でも、X と Y は全部入り、Z から、A の順に m 人を選びます。

だから、違いは、Z から選ぶ m 人だけです。Z の中での A の順と B の順は、関係なくばらばらなので、両方で選ばれる人数の平均は `m × m ÷ |Z|` です。

```
f の平均（m のとき） = m − m² ÷ (N − 2K + m) = m (N − 2K) ÷ (N − 2K + m)
```

m 人が重なる確率は `C(K, m) × C(N−K, K−m) ÷ C(N, K)` です。m について全部足し、最後に `(N!)²` を掛けます。

割り算の逆元は、前もって 10^6 まで計算しておきます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
3 1
```

出力
```text
6
```

m = 1 の確率が 1/3、そのときの平均が 1/2 で、36 × 1/6 = 6 です。

## コード

```python
import sys

MOD = 998244353


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    top = max(data[1::2])
    fact = [1] * (top + 1)
    for i in range(1, top + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (top + 1)  # 階乗の逆元
    inv[top] = pow(fact[top], MOD - 2, MOD)
    for i in range(top, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    out = []
    for i in range(1, len(data), 2):
        N, K = data[i], data[i + 1]
        d = N - 2 * K
        total = 0
        for m in range(1, K + 1):
            # C(K, m) C(N-K, K-m) m / (d + m) から、m によらない部分を除いたもの
            s = inv[m] * inv[K - m] % MOD * inv[K - m] % MOD
            z = d + m
            s = s * inv[z] % MOD * m % MOD  # 1 / (N-2K+m)! をここで掛ける
            total += s * (inv[z] * fact[z - 1] % MOD) % MOD
        total = total % MOD * d % MOD * fact[K] % MOD * fact[N - K] % MOD
        total = total * inv[N] % MOD * fact[K] % MOD * fact[N - K] % MOD
        out.append(total * fact[N] % MOD * fact[N] % MOD)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N の合計)

## 間違えやすいところ

- N = 2K のときは、どちらも全員が選ばれるので、答えは 0 です。

## 覚えておきたいこと

全部の順列での合計は、**平均 × 個数**。「必ず同じ部分」を除いて、残りだけを考える。
