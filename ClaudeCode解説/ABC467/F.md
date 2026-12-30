# ABC467 F - Email Scheduling Optimization

[問題ページ](https://atcoder.jp/contests/abc467/tasks/abc467_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：返信の遅い順に書く。セグメント木で最大を持つ**

## 問題の要約

N 通のメールがあり、j 番目は、書くのに A_j 分、送ってから返信まで B_j 分かかります。同時には 1 通しか書けません。全部の返信が届く、最も早い時刻を考えます。A_i か B_i を変える更新を Q 回行い、毎回答えてください。

- N, Q ≤ 10^5

## 考え方

### 書く順番

返信に時間がかかるものから先に書く、つまり **B の大きい順**が最善です（隣同士を入れかえて考えると分かる）。このとき、答えは

```
max_j （ j 番目までの A の合計 + B_j ）
```

### 更新

B が変わると、順番も変わります。そこで、出てくる「(B の値, メール)」の組を**先に全部集めて**並べ、場所を決めておきます。使っていない場所は、A = 0、値 = 0 とします。

**セグメント木**の区間に、

- `s` = A の合計
- `best` = 区間の中だけで見た、`（A の合計） + B` の最大

を持つと、左右の区間は、`best = max(左の best, 左の s + 右の best)` で合わせられます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3
3 2
4 1
1 1 5
2 2 9
1 2 1
```

出力
```text
9
11
10
```

1 回目の後は、A = (5, 2)、B = (4, 1) なので max(5 + 4, 7 + 1) = 9 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    B = data[2 + N:2 + 2 * N]
    p = 2 + 2 * N
    # (B, 組の番号) を 1 つの数にして、B の大きい順に並べる
    items = [(b << 20) + i for i, b in enumerate(B)]
    for q in range(Q):
        if data[p + 3 * q] == 2:
            items.append((data[p + 3 * q + 2] << 20) + N + q)
    items.sort(reverse=True)
    place = [0] * (N + Q)
    for k, x in enumerate(items):
        place[x & 1048575] = k
    size = 1 << len(items).bit_length()
    s = [0] * (2 * size)
    best = [0] * (2 * size)
    for i in range(N):
        s[size + place[i]] = A[i]
        best[size + place[i]] = A[i] + B[i]
    for v in range(size - 1, 0, -1):
        s[v] = s[2 * v] + s[2 * v + 1]
        best[v] = max(best[2 * v], s[2 * v] + best[2 * v + 1])

    def update(k, a, b):
        v = size + k
        s[v] = a
        best[v] = b
        v >>= 1
        while v:
            l = 2 * v
            x = s[l]
            s[v] = x + s[l + 1]
            y, z = best[l], x + best[l + 1]
            best[v] = y if y > z else z
            v >>= 1

    now = list(range(N))  # メールごとの、今の組の番号
    out = []
    for q in range(Q):
        kind, i, x = data[p + 3 * q:p + 3 * q + 3]
        i -= 1
        if kind == 1:
            A[i] = x
        else:
            update(place[now[i]], 0, 0)
            B[i] = x
            now[i] = N + q
        update(place[now[i]], A[i], A[i] + B[i])
        out.append(best[1])
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log (N + Q))

## 間違えやすいところ

- 使っていない場所の best は 0 でよいです。左の s は、左の best より必ず小さいからです。

## 覚えておきたいこと

「作業 → 待ち時間」は、**待ち時間の長い順**。順番の変わる更新は、先に全部の場所を用意しておく。
