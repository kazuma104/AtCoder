# ABC242 E - (∀x∀)

[問題ページ](https://atcoder.jp/contests/abc242/tasks/abc242_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前半を26進法の数と見る**

## 問題の要約

長さ N の英大文字の文字列 S について、辞書順で S 以下の回文は何個ありますか（998244353 で割った余り、T 個のテスト）。

- N の合計 ≤ 10^6

## 考え方

回文は、**前半（真ん中を含む）**だけで決まります。前半を H とします。

- 前半が S の前半より小さい → 必ず S より前に来る
- 前半が S の前半と同じ → 実際に回文を作って、S 以下か確かめる

「前半が小さいもの」の個数は、文字を 0〜25 の数字と見た**26進法の数**そのものです（"AB" なら 0×26 + 1 = 1 個）。

## 小さい例で確認

入力
```text
2
2
AZ
3
ABA
```

出力
```text
1
2
```

1つ目は AA だけです。2つ目は AAA と ABA です。

## コード

```python
import sys
input = sys.stdin.readline

MOD = 998244353
for _ in range(int(input())):
    N = int(input())
    S = input().strip()
    half = S[:(N + 1) // 2]
    ans = 0
    for c in half:
        ans = (ans * 26 + ord(c) - 65) % MOD
    palindrome = half + half[:N // 2][::-1]
    if palindrome <= S:
        ans += 1
    print(ans % MOD)
```

計算量：O(N の合計)

## 間違えやすいところ

- N が奇数のとき、真ん中の文字は1回だけ使います。

## 覚えておきたいこと

回文の個数は**前半だけ**で数える。「辞書順で前」は、26進法の大小。
