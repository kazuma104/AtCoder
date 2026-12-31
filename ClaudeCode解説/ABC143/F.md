# ABC143 F - Distinct Numbers

[問題ページ](https://atcoder.jp/contests/abc143/tasks/abc143_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逆に考える**

## 問題の要約

N 枚のカードがあり、違う数が書かれた K 枚を選んで食べることを繰り返します。K = 1〜N のそれぞれについて、できる最大の回数を求めてください。

- N ≤ 3×10^5

## 考え方

### 「x 回できるか」を考える

x 回の操作で、同じ数のカードは1回に1枚しか使えないので、最大で x 枚しか使えません。数 v の枚数を c_v とすると、使える枚数の合計は `Σ min(c_v, x)` です。

x 回できる条件は `Σ min(c_v, x) ≥ K × x` です（この条件を満たせば、うまく分けられます）。

つまり、`f(x) = Σ min(c_v, x) ÷ x`（切り捨て）が K 以上なら、x 回できます。

### f(x) を全部計算する

`Σ min(c_v, x)` は、x を 1 増やすと「c_v ≥ x である数の種類」だけ増えます。だから、全部の x について O(N) で計算できます。

f(x) は x が増えると減る（増えない）ので、K を 1 から増やしながら、x を大きい方から下げていけば、全部の答えが求まります。

## 小さい例で確認

入力
```text
3
2 1 2
```

出力
```text
3
1
0
```

2 が2枚、1 が1枚。K=2 では {2,1} の1回です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))

count = [0] * (N + 1)
for a in A:
    count[a] += 1

kinds = [0] * (N + 2)  # kinds[x] = x 枚以上ある数の種類
for c in count:
    kinds[c] += 1
kinds[0] = 0
for x in range(N - 1, 0, -1):
    kinds[x] += kinds[x + 1]

f = [0] * (N + 1)
total = 0  # Σ min(c, x)
for x in range(1, N + 1):
    total += kinds[x]
    f[x] = total // x

ans = []
x = N
for K in range(1, N + 1):
    while x > 0 and f[x] < K:
        x -= 1
    ans.append(x)
print("\n".join(map(str, ans)))
```

計算量：O(N)

## 間違えやすいところ

- K を決めて回数を直接数えるのは大変です。回数を決めて K を調べる方が簡単です。

## 覚えておきたいこと

「最大で何回」が難しいときは、**「x 回できるか」と逆に考える**。
