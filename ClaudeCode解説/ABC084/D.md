# ABC084 D - 2017-like Number

[問題ページ](https://atcoder.jp/contests/abc084/tasks/abc084_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数の表 + 累積和**

## 問題の要約

N も (N+1)÷2 も素数である奇数 N を「2017に似た数」とします。範囲 [l, r] の中にいくつあるか、Q 回答えてください。

- Q, r ≤ 10^5

## 考え方

### ① 素数の表を作る

**エラトステネスの篩**を使います。2 の倍数を全部消し、3 の倍数を全部消し……と進めると、消えずに残ったものが素数です。10^5 までの素数が一瞬で分かります。

### ② 累積和

「1〜x の中に、似た数がいくつあるか」を先に計算しておきます。すると、範囲の個数は引き算で求まります。

```
(r までの個数) − (l−1 までの個数)
```

## 小さい例で確認

入力
```text
2
3 7
1 13
```

出力
```text
2
3
```

似た数は 3（2も素数）、5（3も素数）、13（7も素数）です。7 は (7+1)÷2 = 4 が素数ではありません。

## コード

```python
import sys
input = sys.stdin.readline

LIMIT = 10**5
is_prime = [True] * (LIMIT + 1)
is_prime[0] = is_prime[1] = False
for p in range(2, int(LIMIT**0.5) + 1):
    if is_prime[p]:
        for multiple in range(p * p, LIMIT + 1, p):
            is_prime[multiple] = False

# count[x] = x 以下の、2017に似た数の個数
count = [0] * (LIMIT + 1)
for x in range(1, LIMIT + 1):
    like = x % 2 == 1 and is_prime[x] and is_prime[(x + 1) // 2]
    count[x] = count[x - 1] + like

Q = int(input())
for _ in range(Q):
    l, r = map(int, input().split())
    print(count[r] - count[l - 1])
```

計算量：O(L log log L + Q)

## 間違えやすいところ

- 質問のたびに数えると、10^5 × 10^5 で間に合いません。
- 引くのは `count[l]` ではなく `count[l - 1]` です。

## 覚えておきたいこと

たくさんの素数判定は**篩**、たくさんの範囲の質問は**累積和**。
