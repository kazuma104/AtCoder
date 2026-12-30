# ABC403 F - Shortest One Formula

[問題ページ](https://atcoder.jp/contests/abc403/tasks/abc403_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：足し算・掛け算・かっこの形ごとに、一番短い式を求める**

## 問題の要約

`1`, `+`, `*`, `(`, `)` だけの式で、値が N になるもののうち、一番短いものを1つ求めてください。

- N ≤ 2000

## 考え方

小さい値から順に、一番短い式を求めていきます。ただし、どこにかっこが必要かは、式の形によって違います。値 n ごとに、次の3種類を持ちます。

- `E[n]`：どんな形でもよい式
- `T[n]`：掛け算の左側に、かっこなしで置ける式（一番外側に `+` がない）
- `F[n]`：掛け算の右側に、かっこなしで置ける式（数、またはかっこ付き）

n が `1, 11, 111, 1111` なら、3つともその数字のままです。それ以外は、

1. 掛け算：`P = T[a] * F[n ÷ a]`（a は 2 以上の約数）の中の最短
2. 足し算：`E[a] + T[n − a]` の中の最短
3. `E[n]` = 1 と 2 の短い方
4. `F[n]` = `(E[n])`
5. `T[n]` = 1 と `F[n]` の短い方

くらべるときは長さだけを見て、式の文字列は、最後に決まったものだけを作ります。足し算を全部試すと `2000² ÷ 2` = 200万回です。

## 小さい例で確認

入力
```text
9
```

出力
```text
（省略）
```

(1+1+1)*(1+1+1) は 15 文字、1+…+1 は 17 文字なので、15 文字の式が答えです。

## コード

```python
def main():
    N = int(input())
    E, T, F = [""] * (N + 1), [""] * (N + 1), [""] * (N + 1)
    e, t = [0] * (N + 1), [0] * (N + 1)  # 長さ
    for n in range(1, N + 1):
        if n in (1, 11, 111, 1111):
            E[n] = T[n] = F[n] = str(n)
        else:
            product = None
            for a in range(2, n):
                if n % a == 0:
                    b = n // a
                    if product is None or t[a] + len(F[b]) + 1 < len(product):
                        product = T[a] + "*" + F[b]
            best, k = 10**9, 0
            for a in range(1, n):
                x = e[a] + t[n - a]
                if x < best:
                    best, k = x, a
            E[n] = E[k] + "+" + T[n - k]
            if product is not None and len(product) < len(E[n]):
                E[n] = product
            F[n] = "(" + E[n] + ")"
            T[n] = F[n]
            if product is not None and len(product) <= len(F[n]):
                T[n] = product
        e[n], t[n] = len(E[n]), len(T[n])
    print(E[N])


main()
```

計算量：O(N²)

## 間違えやすいところ

- `1+1*1+1` のように、かっこを忘れると、値が変わってしまいます。

## 覚えておきたいこと

式を作る問題は、**文法の形（足し算・掛け算・かっこ）ごとに**、一番よいものを持つ。
