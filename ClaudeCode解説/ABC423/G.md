# ABC423 G - Small Multiple 2

[問題ページ](https://atcoder.jp/contests/abc423/tasks/abc423_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：付け足す桁数を増やしながら、前と後ろに分ける**

## 問題の要約

K の倍数で、10 進法の表記に文字列 S を含む、最小の正の整数を求めてください（テストケースは T 個）。

- T ≤ 200、K ≤ 10^9、S の長さの合計 ≤ 5×10^5

## 考え方

答えは `a S b`（a が前に付ける数、b が後ろに付ける数）の形です。

### 桁数

後ろに 9 桁付ければ、10^9 個の続いた数を作れるので、必ず K の倍数があります。だから、付け足すのは 9 桁以下です。桁数が少ないほど小さいので、0 桁、1 桁、… と順に試し、できたら終わりです。

### 前に i 桁、後ろに j 桁

|S| = L とすると、

```
a × 10^{L + j} + S × 10^j + b ≡ 0   (mod K)
```

b は 0 以上 10^j 未満なら何でもよいので、「`−(a × 10^{L+j} + S × 10^j) を K で割った余り` が `10^j` 未満」となる、**一番小さい a** を探します（i 桁なので 10^{i−1} 以上）。

これは、「`(P x + Q) mod K` が、ある範囲に入る最小の x」という問題で、**ユークリッドの互除法**と同じ速さで解けます。

### 1次式の余りが範囲に入る最小の x

`l ≤ P x mod K ≤ r` となる最小の x ≥ 0 を求めます。

- l = 0 なら x = 0
- 1周しないうちに範囲に入る（`⌈l/P⌉ × P ≤ r`）なら、それが答え
- そうでなければ、`P x − K y` が範囲に入るような、最小の y を探す。これは、P で割った余りの、小さい問題になる

同じ桁数の候補（分け方は 10 通り以下）は、文字列としてくらべて、一番小さいものを選びます。

## 小さい例で確認

入力
```text
3
13 5
12 34
99 100
```

出力
```text
52
348
10098
```

3つ目は、4桁では見つからず、100 の後ろに 98 を付けた 10098 = 99 × 102 が最小です。

## コード

```python
import sys


def first(P, K, l, r):  # l <= P x mod K <= r となる最小の x（なければ -1）
    if l == 0:
        return 0
    P %= K
    if P == 0:
        return -1
    x = (l + P - 1) // P
    if P * x <= r:
        return x
    # P x - K y が l 以上 r 以下。つまり K y mod P が (-r) mod P 以上 (-l) mod P 以下
    y = first(K % P, P, -r % P, -l % P)
    if y < 0:
        return -1
    return (l + K * y + P - 1) // P


def solve(K, S):
    L = len(S)
    s = 0
    for i in range(0, L, 9):
        part = S[i:i + 9]
        s = (s * 10 ** len(part) + int(part)) % K
    power = pow(10, L, K)
    for total in range(10):  # 付け足す桁数
        best = None
        for i in range(total + 1):
            j = total - i
            ten = 10**j
            P = power * ten % K
            Q = s * ten % K
            low = 0
            if i > 0:
                low = 10 ** (i - 1)
            # b = -(P (low + x) + Q) mod K が ten 未満
            now = (P * low + Q) % K
            if i == 0:
                a = 0
                if -now % K >= ten:
                    continue
            else:
                w = min(ten, K) - 1
                # -now - P x の余りが 0 以上 w 以下、つまり P x mod K が -now-w 〜 -now
                l, r = (-now - w) % K, -now % K
                x = 0 if l > r else first(P, K, l, r)
                if x < 0 or low + x >= 10**i:
                    continue
                a = low + x
            b = -(P * a + Q) % K
            text = (str(a) if i else "") + S + (str(b).zfill(j) if j else "")
            if best is None or text < best:
                best = text
        if best is not None:
            return best


data = sys.stdin.read().split()
for t in range(int(data[0])):
    print(solve(int(data[1 + 2 * t]), data[2 + 2 * t]))
```

計算量：O(10 |S| + 55 log K)（1つのテストケースごと）

## 間違えやすいところ

- 前に付けた数の最初の桁は、0 にできません。
- 範囲が 0 をまたぐときは、x = 0 がもう条件に合っています。

## 覚えておきたいこと

桁の条件は、**桁数の少ない順に、前と後ろの桁数を決めて**試す。余りが範囲に入る最小の x は、互除法。
