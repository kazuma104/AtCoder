# ABC456 G - Count Holidays

[問題ページ](https://atcoder.jp/contests/abc456/tasks/abc456_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長い区間だけを、包除原理の式で計算**

## 問題の要約

N 日のうち、`x` の日は勤務、`.` の日は勤務か休日を自由に選びます。続く休日の最長が、ちょうど k 日になる選び方の個数を、k = 1〜N について、998244353 で割った余りで求めてください。

- N ≤ 2×10^5

## 考え方

### 「k 日以下」を数える

`F(k)` = 最長が k 日以下の選び方の個数、とすれば、答えは `F(k) − F(k − 1)` です。

`x` で区切られた、自由な日のかたまりは独立なので、F(k) は、かたまりごとの個数の**積**です。長さ L のかたまりで、続く休日が k 以下の選び方を `g_k(L)` とします。

- L ≤ k なら、`g_k(L) = 2^L`
- L > k なら、下の式

L > k のかたまりは `N ÷ k` 個以下です。

### g_k(L) の式

最後に勤務日を1つ付けると、「休日 0〜k 日 + 勤務 1 日」のまとまりの列で、合計 L + 1 日のものになります。この個数は、多項式の逆数

```
(1 − x) ÷ (1 − 2x + x^{k+2})
```

の `x^{L+1}` の係数です。`1 ÷ (1 − 2x + x^m)` の `x^n` の係数は、x^m を j 回使うと考えて、

```
Σ_j (−1)^j × C(n − (m − 1) j, j) × 2^{n − m j}
```

項の数は `L ÷ k` 個くらいなので、全部の k で合計すると、`N/1 + N/2 + …` で O(N log N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
..x.
```

出力
```text
5
2
0
0
```

全部で 8 通りです。全部勤務が 1 通り、1, 2 日目が両方休日なのが（4 日目はどちらでもよいので）2 通り、残りの 5 通りが 1 日です。

## コード

```python
def main():
    MOD = 998244353
    N = int(input())
    S = input()
    lengths = {}
    for part in S.split("x"):
        if part:
            lengths[len(part)] = lengths.get(len(part), 0) + 1
    fact = [1] * (N + 2)
    for i in range(1, N + 2):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 2)
    inv[N + 1] = pow(fact[N + 1], -1, MOD)
    for i in range(N + 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    power = [1] * (N + 2)
    for i in range(1, N + 2):
        power[i] = power[i - 1] * 2 % MOD

    def u(n, m):  # 1 / (1 - 2x + x^m) の x^n の係数
        total = 0
        j = 0
        sign = 1
        while n - m * j >= 0:
            a = n - (m - 1) * j
            total += sign * (
                fact[a] * inv[j] % 998244353 * inv[a - j] % 998244353 * power[a - j] % 998244353
            )
            sign = -sign
            j += 1
        return total

    longs = sorted(lengths, reverse=True)
    small = 1  # k 以下のかたまりの分
    before = 1
    for k in range(1, N + 1):
        while longs and longs[-1] <= k:
            L = longs.pop()
            small = small * pow(power[L], lengths[L], MOD) % MOD
        now = small
        for L in longs:
            g = (u(L + 1, k + 2) - u(L, k + 2)) % MOD
            now = now * pow(g, lengths[L], MOD) % MOD
        print((now - before) % MOD)
        before = now


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 「0 日以下」（全部勤務）は、1 通りです。

## 覚えておきたいこと

最長がちょうど k は、**「k 以下」の差**。長い部分は N ÷ k 個しかないので、合計は N log N。
