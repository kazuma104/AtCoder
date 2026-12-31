# ABC054 A - One Card Poker

[問題ページ](https://atcoder.jp/contests/abc054/tasks/abc054_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1 を 14 と考える**

## 問題の要約

1〜13 のカードの強さは、`2 < 3 < … < 13 < 1` です。Alice が A、Bob が B を持っています。勝者（`Alice` か `Bob`）を、同じなら `Draw` を出力してください。

## 考え方

1 だけが特別に強いので、1 を **14 におきかえます**。すると、ふつうの大小の比較だけで決まります。

## 小さい例で確認

入力
```text
1 13
```

出力
```text
Alice
```

1 は 14 と考えるので、13 より強いです。

## コード

```python
A, B = map(int, input().split())
if A == 1:
    A = 14
if B == 1:
    B = 14
if A > B:
    print("Alice")
elif A < B:
    print("Bob")
else:
    print("Draw")
```

計算量：O(1)

## 間違えやすいところ

- 1 をそのままくらべると、一番弱くなってしまいます。

## 覚えておきたいこと

例外は、**ふつうの比較で済む値に直して**から扱う。
