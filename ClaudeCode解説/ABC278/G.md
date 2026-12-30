# ABC278 G - Generalized Subtraction Game

[問題ページ](https://atcoder.jp/contests/abc278/tasks/abc278_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中を取って、まねをする**

## 問題の要約

（対話形式の問題）1〜N のカードが並んでいます。交互に、続いた L 枚以上 R 枚以下のカードを取り、取れなくなった方の負けです。先手か後手を選んで、必ず勝ってください。

- N ≤ 2000

## 考え方

### L < R のとき：まねをする

L 枚と L + 1 枚のどちらかは、N と偶奇が同じです。その枚数を**ちょうど真ん中**から取ると、左右に同じ枚数が残ります。

その後は、相手が取ったのと**左右反対の場所**を取り続けます。相手が取れたなら自分も必ず取れるので、先に取れなくなるのは相手です。先手で勝てます。

### L = R のとき：グランディ数

いつも L 枚を取ります。N − L が偶数ならまねで勝てますが、奇数のときは真ん中から取れません。

そこで、**グランディ数**（ゲームの状態を1つの数にしたもの）を使います。続いた n 枚のグランディ数は、

```
g[n] = mex( g[i] XOR g[n − L − i] )   （i は左に残す枚数）
```

です（mex は、入っていない最小の 0 以上の整数）。全部のかたまりの g の XOR が 0 なら、次に取る人の負けです。

- g[N] が 0 なら後手、そうでなければ先手を選ぶ
- 自分の番では、取った後の XOR が 0 になる取り方を探す

g の計算は `N²/2` = 200万回くらいです。

## 小さい例で確認

```text
（省略）
```

N = 6, L = 1, R = 2 なら、2枚を真ん中（3, 4）から取り、後はまねをします。

## コード

```python
import sys


def main():
    N, L, R = map(int, input().split())

    def play(x, y):  # 取って、相手の手を受け取る
        print(x, y, flush=True)
        a, b = map(int, input().split())
        if a <= 0:  # 終わり
            sys.exit()
        return a, b

    if L < R:
        size = L if (N - L) % 2 == 0 else L + 1
        print("First")
        a, b = play((N - size) // 2 + 1, size)
        while True:
            a, b = play(N + 2 - a - b, b)  # 左右反対の場所

    # いつも L 枚を取るとき
    g = [0] * (N + 1)
    for n in range(L, N + 1):
        exist = {g[i] ^ g[n - L - i] for i in range((n - L) // 2 + 1)}
        while g[n] in exist:
            g[n] += 1
    segments = [(1, N)]  # 残っているかたまり（始まり、枚数）

    def take(a):  # a から L 枚を取った後のかたまりを作る
        for k, (s, n) in enumerate(segments):
            if s <= a < s + n:
                segments[k] = (s, a - s)
                segments.append((a + L, s + n - a - L))
                return

    def choose():  # XOR が 0 になる取り方を探す
        total = 0
        for s, n in segments:
            total ^= g[n]
        for s, n in segments:
            for i in range(n - L + 1):
                if g[i] ^ g[n - L - i] ^ g[n] == total:
                    return s + i

    if g[N] == 0:
        print("Second", flush=True)
        a, b = map(int, input().split())
        if a <= 0:
            return
        take(a)
    else:
        print("First")
    while True:
        x = choose()
        take(x)
        a, b = play(x, L)
        take(a)


main()
```

計算量：O(N²)

## 間違えやすいところ

- 出力のたびに `flush` をします。
- 後手で、相手が最初から取れないこと（L > N）は、制約からありません。

## 覚えておきたいこと

対称な形のゲームは、**真ん中を取ってまねをする**と勝てる。できないときはグランディ数。
