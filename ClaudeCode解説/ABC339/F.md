# ABC339 F - Product Equality

[問題ページ](https://atcoder.jp/contests/abc339/tasks/abc339_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きな数は、余りでくらべる**

## 問題の要約

1000桁までの整数が N 個あります。`A_i × A_j = A_k` となる組 (i, j, k) は何個ありますか。

- N ≤ 1000

## 考え方

1000桁の掛け算を 100万回行い、さらに一致するものを探すのは大変です。

そこで、大きな数 P で割った**余り**でくらべます。本当に等しければ、余りも等しくなります。逆に、余りが等しくても、本当は違うことがありますが、P が十分大きければ、その確率はとても低いです。

- P は 25 桁くらいの大きな数を選ぶ（組が 10^9 個あるので、小さい P だとたまたま一致するものが出る）
- 決まった有名な数だと、わざと一致する入力を作られることがあるので、P は**ランダム**に選ぶ

A_k の余りの個数を辞書に入れ、i と j の組ごとに、`（余りの積） % P` を辞書で調べます。

## 小さい例で確認

入力
```text
5
2
3
6
12
24
```

出力
```text
6
```

2×3=6、2×6=12、2×12=24 と、逆の順番です。

## コード

```python
import sys
import random


def main():
    data = sys.stdin.read().split()
    sys.set_int_max_str_digits(0)
    # 素数でなくても、大きなランダムな数なら、たまたま一致する確率はとても低い
    P = random.randrange(10**24, 10**25) * 2 + 1
    A = [int(x) % P for x in data[1:]]
    count = {}
    for a in A:
        count[a] = count.get(a, 0) + 1
    ans = 0
    n = len(A)
    for i in range(n):
        a = A[i]
        ans += count.get(a * a % P, 0)
        for j in range(i + 1, n):
            c = a * A[j] % P
            if c in count:
                ans += 2 * count[c]
    print(ans)


main()
```

計算量：O(N² + （入力の長さ）²)

## 間違えやすいところ

- 同じ値がいくつもあることがあるので、個数を数えます。

## 覚えておきたいこと

大きな数が等しいかは、**大きなランダムな数で割った余り**でくらべる。
