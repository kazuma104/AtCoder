# ABC303 C - Dash

[問題ページ](https://atcoder.jp/contests/abc303/tasks/abc303_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1歩ずつそのまま動かす**

## 問題の要約

体力 H で原点から N 回動きます。1回動くと体力が1減り、マイナスになると倒れます。アイテムのある点に着いたとき、体力が K 未満なら、アイテムを使って体力を K にします（1回だけ）。最後まで倒れずに動けるか判定してください。

- N, M ≤ 2×10^5

## 考え方

問題文のとおりに動かします。

アイテムの場所を**集合（set）**に入れておけば、「今の場所にアイテムがあるか」がすぐに分かります。使ったら集合から消します。

## 小さい例で確認

入力
```text
4 2 3 1
RUDL
-1 0
1 0
```

出力
```text
Yes
```

最後は体力 0 ですが、マイナスではないので倒れません。

## コード

```python
import sys
input = sys.stdin.readline

N, M, H, K = map(int, input().split())
S = input().strip()
items = set()
for _ in range(M):
    x, y = map(int, input().split())
    items.add((x, y))
move = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}
x = y = 0
ok = True
for c in S:
    dx, dy = move[c]
    x += dx
    y += dy
    H -= 1
    if H < 0:
        ok = False
        break
    if H < K and (x, y) in items:
        items.discard((x, y))
        H = K
print("Yes" if ok else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- 体力が K 以上のときは、アイテムは使われずに残ります。

## 覚えておきたいこと

「その場所に何かあるか」は、**座標の組を集合に入れて**調べる。
