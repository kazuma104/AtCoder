# ABC289 F - Teleporter Takahashi

[問題ページ](https://atcoder.jp/contests/abc289/tasks/abc289_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2回反転すると、まっすぐ動く**

## 問題の要約

点 (s_x, s_y) から始めて、長方形 R の中の格子点を選び、その点について対称な場所へ移る操作を、100万回以下行います。(t_x, t_y) に着けるか判定し、着けるなら操作の列を1つ答えてください。

- 座標は 0〜2×10^5

## 考え方

中心 p について反転すると、x は `2p − x` になります。

### 偶奇

`2p − x` と x の偶奇は同じなので、s と t の偶奇が、x と y の両方で同じでなければなりません。

### 2回続けると

p で反転し、次に p + 1 で反転すると、

```
x → 2p − x → 2(p + 1) − (2p − x) = x + 2
```

と、ちょうど **+2** だけ動きます。逆の順番なら −2 です。x と y は同時に別々の向きへ動かせます。

ただし、長方形の横幅が1点だけ（a = b）のときは、x は動かせず、2回で元にもどるだけです。

### 手順

操作の回数が偶数のときと、奇数のときを試します。

- 奇数なら、最初に (a, c) で1回反転する
- 残りの差が 0 でない向きに、幅がなければ失敗
- 差が 0 になるまで、2回ずつの組で ±2 動かす

反転後の差は多くても 40万くらいなので、組は20万回、操作は約40万回で済みます。

## 小さい例で確認

入力
```text
1 2 7 8
7 9 0 3
```

出力
```text
Yes
（省略）
```

2回の反転で (1, 2) から (3, 4) などへ動けます。

## コード

```python
def solve():
    sx, sy = map(int, input().split())
    tx, ty = map(int, input().split())
    a, b, c, d = map(int, input().split())
    if (sx - tx) % 2 or (sy - ty) % 2:
        return None
    for first in (0, 1):
        x, y = sx, sy
        moves = []
        if first:
            moves.append((a, c))
            x, y = 2 * a - x, 2 * c - y
        if (x != tx and a == b) or (y != ty and c == d):
            continue
        while x != tx or y != ty:
            p = [a, a]
            q = [c, c]
            if x < tx:  # +2
                p = [a, a + 1]
                x += 2
            elif x > tx:  # -2
                p = [a + 1, a]
                x -= 2
            if y < ty:
                q = [c, c + 1]
                y += 2
            elif y > ty:
                q = [c + 1, c]
                y -= 2
            moves.append((p[0], q[0]))
            moves.append((p[1], q[1]))
        return moves
    return None


moves = solve()
if moves is None:
    print("No")
else:
    print("Yes")
    for x, y in moves:
        print(x, y)
```

計算量：O(座標の差)

## 間違えやすいところ

- a = b で x が合っていなくても、奇数回の反転で合うことがあります。両方試します。

## 覚えておきたいこと

反転（折り返し）を**2回続けると平行移動**になる。
