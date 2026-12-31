# ABC279 F - BOX

[問題ページ](https://atcoder.jp/contests/abc279/tasks/abc279_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：箱にグループの代表を入れる**

## 問題の要約

N 個の箱にボールが1個ずつ入っています。「箱 Y の中身を全部箱 X に移す」「新しいボールを箱 X に入れる」「ボール X がどの箱にあるか答える」を Q 回行ってください。

- N, Q ≤ 3×10^5

## 考え方

箱の中身を1個ずつ移すと遅いので、**UnionFind** を使います。同じ箱のボールを1つのグループにします。

さらに、

- `root[x]` = 箱 x のグループの代表のボール（空なら −1）
- `box[代表]` = そのグループが入っている箱

を持ちます。

- 移す（Y → X）：
  - Y が空なら、何もしない
  - X が空なら、Y のグループをそのまま X のものにする
  - 両方あれば、2つのグループをつなぐ
  - 最後に、Y を空にする
- 入れる：新しいボールを作り、X のグループにつなぐ（空なら、そのボールが代表）
- 答える：ボールの代表を探し、その箱を答える

## 小さい例で確認

入力
```text
2 5
3 2
1 1 2
2 2
3 2
3 3
```

出力
```text
2
1
2
```

箱2の中身を箱1に移した後、新しいボール3が箱2に入ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    root = list(range(N + 1))
    box = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    out = []
    pos = 2
    for _ in range(Q):
        t, x = data[pos], data[pos + 1]
        pos += 2
        if t == 1:
            y = data[pos]
            pos += 1
            if root[y] < 0:
                continue
            if root[x] < 0:
                root[x] = root[y]
                box[root[x]] = x
            else:
                parent[root[y]] = root[x]
            root[y] = -1
        elif t == 2:
            ball = len(parent)
            parent.append(ball)
            box.append(x)
            if root[x] < 0:
                root[x] = ball
            else:
                parent[ball] = root[x]
        else:
            out.append(box[find(x)])
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log(N + Q))

## 間違えやすいところ

- 空の箱を移すことも、空の箱に移すこともあります。

## 覚えておきたいこと

中身を全部移すときは、**グループの代表だけ**を動かす。
