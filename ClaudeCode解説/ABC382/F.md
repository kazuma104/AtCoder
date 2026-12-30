# ABC382 F - Falling Bars

[問題ページ](https://atcoder.jp/contests/abc382/tasks/abc382_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：下にあるバーから順に、落ちる場所を決める**

## 問題の要約

H×W のマスに N 本の横長のバー（1 × L_i）があります。全部のバーが、下に何かあるまで落ちます。最後の行を答えてください。

- H, W, N ≤ 2×10^5

## 考え方

バーの上下の順番は変わらないので、**下にあるもの**（R_i が大きいもの）から順に、最後の場所を決められます。

列ごとに、「今までに積もったものの、一番上の行」`top[列]` を持ちます（最初は `H + 1`）。バー i は、自分がおおう列の top の**最小**の、1つ上で止まります。

```
R'_i = min(top[C_i 〜 C_i + L_i − 1]) − 1
```

止まったら、その範囲の top を全部 R'_i にします。

「範囲の最小」と「範囲を同じ値にする」が必要なので、**セグメント木**を使います。新しい値は、いつもその範囲の今までのどの値よりも小さいので、「範囲を、この値以下にする」と考えてよく、印を下へ伝えなくても、上に残しておくだけで正しく動きます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 4 3
1 1 2
2 2 2
1 4 1
```

出力
```text
2
3
3
```

バー 2 が 3 行目、その上にバー 1 が 2 行目、バー 3 は 3 行目です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[:3]
    size = 1
    while size < W:
        size *= 2
    low = [H + 1] * (2 * size)  # 区間の最小
    mark = [H + 1] * (2 * size)  # 区間全体への「この値以下にする」印
    order = sorted(range(N), key=lambda i: -data[3 + 3 * i])
    ans = [0] * N
    for i in order:
        c, length = data[4 + 3 * i] - 1, data[5 + 3 * i]
        l, r = c + size, c + length + size
        x = H + 1
        # 上にある印も見る
        for v in (l, r - 1):
            while v:
                if mark[v] < x:
                    # この印の区間は、必ずバーの範囲と重なる
                    x = mark[v]
                v >>= 1
        a, b = l, r
        while a < b:
            if a & 1:
                if low[a] < x:
                    x = low[a]
                a += 1
            if b & 1:
                b -= 1
                if low[b] < x:
                    x = low[b]
            a >>= 1
            b >>= 1
        x -= 1
        ans[i] = x
        a, b = l, r
        while a < b:
            if a & 1:
                low[a] = mark[a] = x
                a += 1
            if b & 1:
                b -= 1
                low[b] = mark[b] = x
            a >>= 1
            b >>= 1
        for v in (l >> 1, r - 1 >> 1):
            while v:
                y = low[2 * v] if low[2 * v] < low[2 * v + 1] else low[2 * v + 1]
                if y < low[v]:
                    low[v] = y
                v >>= 1
    print("\n".join(map(str, ans)))


main()
```

計算量：O((N + W) log W)

## 間違えやすいところ

- 時刻ごとに1マスずつ動かすと、間に合いません。

## 覚えておきたいこと

落ちるものは、**下から順に**場所を決める。列ごとの高さをセグメント木で持つ。
