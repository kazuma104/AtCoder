# ABC373 G - No Cross Matching

[問題ページ](https://atcoder.jp/contests/abc373/tasks/abc373_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番下の点から見て、数がつりあう所で分ける**

## 問題の要約

平面に P が N 個、Q が N 個あります（3点が一直線に並ぶことはない）。P と Q を1つずつ線分で結んで、どの2本も交わらないようにしてください。

- N ≤ 300

## 考え方

いつも、必ずできます。**分けて、小さい問題にする**方法で作ります。

1. 残っている点の中で、一番下（同じなら左）の点 s を取る
2. ほかの点を、s から見た**角度の順**に並べる
3. 順に見ていき、「s と違う種類の点 t で、それより前の点の P と Q の個数が同じ」になる t を見つけて、s と t を結ぶ
4. t より前の点だけ、後の点だけで、それぞれ同じことをする

s と t を結んだ直線の、右側と左側に点が分かれるので、別々の側の線分は交わりません。

3 の t が必ずあることは、s の種類を +1、もう一方を −1 として数えると、最初は +1、最後は 0 になるので、初めて 0 になる所がそうだと分かります。

角度の比較は、s が一番下なので、どの点も上半分にあり、外積（整数の計算）だけでできます。

## 小さい例で確認

入力
```text
3
0 0
2 4
4 2
0 2
2 0
4 4
```

出力
```text
（省略）答えは何通りもあります。
```

(0, 0) から見て、角度の順に進めて組にします。

## コード

```python
from functools import cmp_to_key

N = int(input())
points = [tuple(map(int, input().split())) + (i // N, i % N) for i in range(2 * N)]
R = [0] * N
stack = [points]
while stack:
    rest = stack.pop()
    if not rest:
        continue
    s = min(rest, key=lambda p: (p[1], p[0]))
    x, y = s[0], s[1]
    others = [p for p in rest if p is not s]

    def compare(p, q):  # 外積がプラスなら、p の方が先
        cross = (p[0] - x) * (q[1] - y) - (p[1] - y) * (q[0] - x)
        return -1 if cross > 0 else 1

    others.sort(key=cmp_to_key(compare))
    balance = 1
    for i, t in enumerate(others):
        balance += 1 if t[2] == s[2] else -1
        if balance == 0:
            break
    if s[2] == 0:
        R[s[3]] = t[3] + 1
    else:
        R[t[3]] = s[3] + 1
    stack.append(others[:i])
    stack.append(others[i + 1:])
print(*R)
```

計算量：O(N² log N)

## 間違えやすいところ

- どの組でもよいわけではなく、両側の P と Q の個数が、それぞれ同じになるように分けます。

## 覚えておきたいこと

「交わらないように結ぶ」は、**1本で点を2つに分けて、両側を別々に解く**。
