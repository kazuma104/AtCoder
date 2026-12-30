# ABC246 F - typewriter

[問題ページ](https://atcoder.jp/contests/abc246/tasks/abc246_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：段の組み合わせで包除原理**

## 問題の要約

N 段のキーボードがあり、i 段目では S_i の文字が打てます。1つの段だけを使って打てる、長さ L の文字列は全部で何通りですか（998244353 で割った余り）。

- N ≤ 18、L ≤ 10^9

## 考え方

i 段目だけで打てる文字列は `(文字の種類)^L` 通りです。でも、複数の段で打てる文字列を重ねて数えてしまいます。

### 包除原理

段の集合 T について、「T の**どの段でも**打てる文字列」は、共通の文字だけを使うものなので、`(共通の文字の数)^L` 通りです。

「どれか1つの段で打てる」文字列の数は、

```
Σ (空でない T) (−1)^(|T|+1) × (共通の文字の数)^L
```

T は `2^18` = 約26万通りです。文字の集合をビットで表すと、共通部分は AND で求まります。`c^L` は c = 0〜26 について先に計算しておきます。

## 小さい例で確認

入力
```text
2 2
ab
ac
```

出力
```text
7
```

4 + 4 − 1 = 7 です（"aa" は両方で打てる）。

## コード

```python
def main():
    N, L = map(int, input().split())
    MOD = 998244353
    keys = [sum(1 << (ord(c) - 97) for c in input()) for _ in range(N)]
    power = [pow(c, L, MOD) for c in range(27)]
    ans = 0
    common = [0] * (1 << N)
    common[0] = (1 << 26) - 1
    sign = [-1] * (1 << N)
    for t in range(1, 1 << N):
        low = t & -t
        common[t] = common[t ^ low] & keys[low.bit_length() - 1]
        sign[t] = -sign[t ^ low]
        ans += sign[t] * power[bin(common[t]).count("1")]
    print(ans % MOD)


main()
```

計算量：O(2^N)

## 間違えやすいところ

- 共通の文字が 0 個のときは 0 通りです（L ≥ 1 なので `0^L = 0`）。

## 覚えておきたいこと

「どれか1つに当てはまる」の個数は、**共通部分の個数を足し引き**（包除原理）。
