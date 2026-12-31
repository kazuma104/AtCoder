# ABC239 D - Prime Sum Game

[問題ページ](https://atcoder.jp/contests/abc239/tasks/abc239_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：相手がどう選んでも素数にならないか**

## 問題の要約

高橋君が A〜B から、次に青木君が C〜D から整数を選びます。和が素数なら青木君、そうでなければ高橋君の勝ちです。どちらが勝ちますか。

- 数は 100 以下

## 考え方

高橋君が勝てる ⇔ 「青木君が**何を選んでも**、和が素数にならない」ような数が、A〜B の中に**1つでもある**

数は小さいので、全部の組を調べます。Python の `any`（どれか1つでも）と `all`（全部）を使うと、そのまま書けます。

## 小さい例で確認

入力
```text
2 3 3 4
```

出力
```text
Aoki
```

2なら 2+3 = 5、3なら 3+4 = 7 が素数です。

## コード

```python
def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n**0.5) + 1))


A, B, C, D = map(int, input().split())
win = any(all(not is_prime(x + y) for y in range(C, D + 1)) for x in range(A, B + 1))
print("Takahashi" if win else "Aoki")
```

計算量：O((B−A) × (D−C) × √和)

## 間違えやすいところ

- 高橋君の数ごとに、青木君は違う数を選べます。

## 覚えておきたいこと

先手が勝つ条件は、「**ある手があって、相手のどの手に対しても**勝つ」。
