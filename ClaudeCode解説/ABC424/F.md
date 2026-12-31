# ABC424 F - Adding Chords

[問題ページ](https://atcoder.jp/contests/abc424/tasks/abc424_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：でたらめな数の XOR で、交わりを調べる**

## 問題の要約

円周上の N 個の点を結ぶ線分を、順に書いていきます。すでに書いた線分と交わるときは書きません。それぞれ書けたかどうかを答えてください（どの点も1回しか使われない）。

- N ≤ 10^6、Q ≤ 3×10^5

## 考え方

線分 (A, B) が、すでに書いた線分と交わらないのは、どの線分も「両はしが A と B の間に入る」か「両はしとも外にある」ときです。

そこで、書いた線分ごとに、**でたらめな大きい数** h を決め、両はしの点に同じ h を置きます。A と B の間の点の数を全部 **XOR** すると、

- 両はしが入っている線分は、2回 XOR されて消える
- 片方だけ入っている線分は残る

だから、XOR が 0 なら交わらず、0 でなければ交わります。違う数がたまたま打ち消し合う確率は、60 ビットの数なら、とても小さいです。

区間の XOR は、足し算の代わりに XOR を使った **BIT** で求めます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
8 4
1 5
2 7
3 4
6 8
```

出力
```text
Yes
No
Yes
Yes
```

2−7 は 1−5 と交わるので書きません。

## コード

```python
import sys
import random


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    bit = [0] * (N + 1)
    out = []
    for i in range(2, 2 + 2 * Q, 2):
        a, b = data[i], data[i + 1]
        x = 0
        j = b
        while j:
            x ^= bit[j]
            j &= j - 1
        j = a
        while j:
            x ^= bit[j]
            j &= j - 1
        if x:
            out.append("No")
            continue
        out.append("Yes")
        h = random.randrange(1, 1 << 60)
        for j in (a, b):
            while j <= N:
                bit[j] ^= h
                j += j & -j
    print("\n".join(out))


main()
```

計算量：O(Q log N)

## 間違えやすいところ

- 書かなかった線分の数は、置いてはいけません。

## 覚えておきたいこと

「両方入っているか、両方外か」は、**同じでたらめな数を2か所に置いて XOR** で調べる。
