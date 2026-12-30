# ABC151 E - Max-Min Sums

[問題ページ](https://atcoder.jp/contests/abc151/tasks/abc151_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大になる回数を数える**

## 問題の要約

N 個の数から K 個を選びます。「最大 − 最小」を、全部の選び方について合計し、10^9+7 で割った余りを求めてください。

- N ≤ 10^5

## 考え方

最大の合計と、最小の合計を、別々に計算して引きます。

小さい順に並べ、0から数えて i 番目の数を考えます。

- この数が**最大**になる：残りの K−1 個を、自分より前の i 個から選ぶ → `C(i, K−1)` 通り
- この数が**最小**になる：残りの K−1 個を、自分より後の N−1−i 個から選ぶ → `C(N−1−i, K−1)` 通り

だから、`A_i × (C(i, K−1) − C(N−1−i, K−1))` を全部足せば答えです。同じ数があっても、並べた順番で区別すれば正しく数えられます。

## 小さい例で確認

入力
```text
3 2
1 2 4
```

出力
```text
6
```

1 + 3 + 2 = 6 です。

## コード

```python
N, K = map(int, input().split())
A = sorted(map(int, input().split()))
MOD = 10**9 + 7

# choose[i] = C(i, K-1)
choose = [0] * N
if K - 1 < N:
    choose[K - 1] = 1
for i in range(K, N):
    choose[i] = choose[i - 1] * i % MOD * pow(i - K + 1, MOD - 2, MOD) % MOD

ans = 0
for i, a in enumerate(A):
    ans += a * (choose[i] - choose[N - 1 - i])
print(ans % MOD)
```

計算量：O(N log N + N log MOD)

## 間違えやすいところ

- A にはマイナスの数もあります。Python の `%` は 0 以上の余りを返すので、そのままで大丈夫です。

## 覚えておきたいこと

最大・最小の合計は、**その数が最大になる選び方の数**を数える。
