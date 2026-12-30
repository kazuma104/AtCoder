# ABC434 G - Keyboard

[問題ページ](https://atcoder.jp/contests/abc434/tasks/abc434_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右から左へ読むと、消える文字がすぐに分かる**

## 問題の要約

1〜9 と B（1文字消す）からなる文字列 S に、「1文字を変える」「l〜r 番目を順に打った結果を、整数として 998244353 で割った余りで答える（空なら −1）」を Q 回行ってください。

- N ≤ 8×10^6、Q ≤ 2×10^5

## 考え方

### 右から左へ読む

右から左へ読むと、「これから消さなければならない文字の数」 `skip` を持つだけで、

- B なら skip を 1 増やす
- 数字で skip > 0 なら、その数字は消えるので skip を 1 減らす
- 数字で skip = 0 なら、その数字は**残る**

と、すぐに決まります。残った数字の値は、右から順に `10^（残った個数）` を掛けて足せばよいです。

### セグメント木

S を 32 文字ずつの箱に分け、箱の列でセグメント木を作ります。区間ごとに、

- `back` = 数字を全部消した後、もっと左へ向かう、余った B の数
- `count` = 残る数字の個数
- `value` = 残る数字の値

を持ちます。区間の右に、消す予定が skip 個あるとき、

- skip ≥ count：この区間の数字は全部消える。skip は `skip − count + back` になる
- skip < count：右から skip 個だけ消えたときの値が必要

2つ目は、右の子、左の子の順に下りていけば求まります。右の子の数字が残るなら、左の子の部分の値は変わらないので、作るときに `part` として覚えておきます。だから、どちらか片方の子だけに下りればよく、O(log) です。

1文字変えた後の作り直しでは、右の子だけが変わり、余った B の数が同じなら、`part` をそのまま使えます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 4
12B34
2 1 5
1 4 B
2 1 5
2 3 4
```

出力
```text
134
4
-1
```

変えた後は 12BB4 で、4 だけが残ります。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = bytearray(data[2])
    MOD = 998244353
    ten = [1] * (N + 1)
    for i in range(1, N + 1):
        ten[i] = ten[i - 1] * 10 % 998244353
    BOX = 32
    boxes = N // BOX + 1
    size = 1
    while size < boxes:
        size *= 2
    back = [0] * (2 * size)
    count = [0] * (2 * size)
    value = [0] * (2 * size)
    part = [0] * (2 * size)  # 左の子から残る数字の値

    def scan(l, r, skip):  # l 以上 r 未満を、右から左へ読む
        total = c = 0
        for i in range(r - 1, l - 1, -1):
            x = S[i]
            if x == 66:  # "B"
                skip += 1
            elif skip:
                skip -= 1
            else:
                total = (total + (x - 48) * ten[c]) % 998244353
                c += 1
        return total, c, skip

    def cut(v, skip):  # 区間 v から、右の skip 個を消したときの値（skip < count[v]）
        total = shift = 0
        while v < size:
            r = 2 * v + 1
            c = count[r]
            if skip < c:  # 右の子の数字が残る
                total = (total + part[v] * ten[shift + c - skip]) % 998244353
                v = r
            else:
                skip = skip - c + back[r]
                v = 2 * v
        k = (v - size) * BOX
        return (total + scan(k, min(k + BOX, N), skip)[0]) % 998244353

    def pull(v):
        l, r = 2 * v, 2 * v + 1
        b, c = back[r], count[r]
        if b >= count[l]:
            back[v] = b - count[l] + back[l]
            count[v] = c
            value[v] = value[r]
            part[v] = 0
        else:
            back[v] = back[l]
            count[v] = count[l] - b + c
            x = value[l] if b == 0 else cut(l, b)
            part[v] = x
            value[v] = (x * ten[c] + value[r]) % 998244353

    for k in range(boxes):
        v = size + k
        value[v], count[v], back[v] = scan(k * BOX, min(k * BOX + BOX, N), 0)
    for v in range(size - 1, 0, -1):
        pull(v)
    out = []
    for q in range(3, 3 + 3 * Q, 3):
        if data[q] == b"1":
            x = int(data[q + 1]) - 1
            S[x] = data[q + 2][0]
            k = x // BOX
            v = size + k
            old_b, old_c = back[v], count[v]
            value[v], count[v], back[v] = scan(k * BOX, min(k * BOX + BOX, N), 0)
            while v > 1:
                x = v >> 1
                b, c = back[x], count[x]
                if v & 1 and back[v] == old_b:  # 右の子が変わり、余った B は同じ
                    count[x] += count[v] - old_c
                    value[x] = (part[x] * ten[count[v]] + value[v]) % 998244353
                else:
                    pull(x)
                old_b, old_c = b, c
                v = x
            continue
        l, r = int(data[q + 1]) - 1, int(data[q + 2])
        a, b = l // BOX, r // BOX
        if a == b:
            total, c, skip = scan(l, r, 0)
            out.append(total if c else -1)
            continue
        total, c, skip = scan(b * BOX, r, 0)
        # 箱 a + 1 〜 b - 1 を、右から順に見る
        nodes = []
        x, y = a + 1 + size, b + size
        ends = []
        while x < y:
            if x & 1:
                ends.append(x)
                x += 1
            if y & 1:
                y -= 1
                nodes.append(y)
            x >>= 1
            y >>= 1
        ends.reverse()
        for v in nodes + ends:
            if skip >= count[v]:
                skip += back[v] - count[v]
            else:
                w = value[v] if skip == 0 else cut(v, skip)
                total = (total + w * ten[c]) % 998244353
                c += count[v] - skip
                skip = back[v]
        w, e, skip = scan(l, a * BOX + BOX, skip)
        total = (total + w * ten[c]) % 998244353
        out.append(total if c + e else -1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q (箱の大きさ + log² N))

## 間違えやすいところ

- 答えの値が 0 でも、数字が残っていれば −1 ではありません（余りが 0 のこともある）。

## 覚えておきたいこと

「後から消す」操作は、**右から左へ読む**と簡単。区間を合わせるときに、一部が消えるなら、片方の子だけに下りられるようにしておく。
