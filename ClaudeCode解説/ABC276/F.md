# ABC276 F - Double Chance

[問題ページ](https://atcoder.jp/contests/abc276/tasks/abc276_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1枚増えたときの、最大値の合計の変化**

## 問題の要約

K = 1〜N について、「最初の K 枚のカードから、もどしながら2回引いたときの、大きい方の数の期待値」を求めてください（mod 998244353）。

- N, A_i ≤ 2×10^5

## 考え方

引き方は `K²` 通りあります。全部の引き方の「大きい方」の合計を `S_K` とすると、期待値は `S_K ÷ K²` です。

### カードが1枚増えたとき

カード a が増えると、新しい引き方は、

- (a, a)：a
- (a, 前のカード) と (前のカード, a)：それぞれ `max(a, 前のカード)`

だから、

```
S_K = S_{K−1} + a + 2 × Σ max(a, 前のカード)
```

`Σ max` は、「a 以下のカードの枚数 × a」と「a より大きいカードの数の合計」を足したものです。

数ごとの「枚数」と「合計」を2つの **BIT** で持てば、1回 O(log) で求まります。

## 小さい例で確認

入力
```text
3
5 7 5
```

出力
```text
5
499122183
443664163
```

K = 2 は (5 + 7 + 7 + 7) ÷ 4 = 26/4 = 13/2 です。

## コード

```python
def main():
    N = int(input())
    A = list(map(int, input().split()))
    MOD = 998244353
    SIZE = 2 * 10**5
    count = [0] * (SIZE + 1)
    total = [0] * (SIZE + 1)
    all_sum = 0
    S = 0
    out = []
    for k, a in enumerate(A, 1):
        c = s = 0  # a 以下のカードの枚数と合計
        i = a
        while i > 0:
            c += count[i]
            s += total[i]
            i &= i - 1
        S += a + 2 * (c * a + all_sum - s)
        all_sum += a
        i = a
        while i <= SIZE:
            count[i] += 1
            total[i] += a
            i += i & -i
        out.append(S % MOD * pow(k * k, MOD - 2, MOD) % MOD)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log(最大値))

## 間違えやすいところ

- カードをもどすので、同じカードを2回引くこともあります。

## 覚えておきたいこと

K を1つずつ増やす問題は、**1つ増えたときの変化**を考える。
