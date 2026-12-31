# ABC250 D - 250-like Number

[問題ページ](https://atcoder.jp/contests/abc250/tasks/abc250_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：qを決めてpの個数を数える**

## 問題の要約

素数 p < q を使って `p × q³` と表せる N 以下の整数は何個ありますか。

- N ≤ 10^18

## 考え方

p は 2 以上なので、`q³ ≤ N ÷ 2`、つまり q は 80万以下です。

100万以下の素数を**エラトステネスのふるい**で求め、「x 以下の素数の個数」の表を作っておきます。

q ごとに、使える p は「q より小さく、`N ÷ q³` 以下」の素数なので、表を見れば個数がすぐに分かります。

違う (p, q) から同じ数はできない（素因数分解は1通り）ので、足すだけです。

## 小さい例で確認

入力
```text
300
```

出力
```text
2
```

2×27 = 54 と 2×125 = 250 です。3×125 = 375 は大きすぎます。

## コード

```python
N = int(input())
MAX = 10**6
prime = bytearray([1]) * (MAX + 1)
prime[0] = prime[1] = 0
for p in range(2, 1001):
    if prime[p]:
        prime[p * p::p] = bytes(len(range(p * p, MAX + 1, p)))
count = [0] * (MAX + 1)  # count[x] = x 以下の素数の個数
for x in range(1, MAX + 1):
    count[x] = count[x - 1] + prime[x]

ans = 0
for q in range(3, MAX + 1):
    if q**3 * 2 > N:
        break
    if prime[q]:
        ans += count[min(q - 1, N // q**3)]
print(ans)
```

計算量：O(10^6 log log 10^6)

## 間違えやすいところ

- p は q より**小さい**という条件を忘れないようにします。

## 覚えておきたいこと

2つの素数の組は、**大きい方（強くしばられる方）を決めて**、もう一方の個数を表で求める。
