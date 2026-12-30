# ABC255 F - Pre-order and In-order

[問題ページ](https://atcoder.jp/contests/abc255/tasks/abc255_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根を見つけて、左右に分ける**

## 問題の要約

二分木の、行きがけ順 P と通りがけ順 I が与えられます。根が頂点 1 の、このような二分木を1つ作ってください（なければ −1）。

- N ≤ 2×10^5

## 考え方

### 根と左右

- 行きがけ順（根 → 左 → 右）では、**最初**が根
- 通りがけ順（左 → 根 → 右）では、根より前が左の部分木、後が右の部分木

だから、根の通りがけ順での場所が分かれば、左の部分木の大きさが分かり、行きがけ順の列も左と右に分けられます。後は同じことを繰り返します。

### できない場合

- P の最初が 1 でない
- 部分木の根が、通りがけ順のその範囲の中にない

深くなることがあるので、再帰の代わりにスタックを使います。範囲は番号で持ち、列を切り出さないようにします。

## 小さい例で確認

入力
```text
3
1 2 3
2 1 3
```

出力
```text
2 3
0 0
0 0
```

1 の左が 2、右が 3 です。

## コード

```python
def main():
    N = int(input())
    P = list(map(int, input().split()))
    I = list(map(int, input().split()))
    if P[0] != 1:
        print(-1)
        return
    place = [0] * (N + 1)  # 通りがけ順での場所
    for i, v in enumerate(I):
        place[v] = i
    left = [0] * (N + 1)
    right = [0] * (N + 1)
    stack = [(0, 0, N)]  # (P での始まり, I での始まり, 大きさ)
    while stack:
        p, i, size = stack.pop()
        v = P[p]
        k = place[v] - i  # 左の部分木の大きさ
        if k < 0 or k >= size:
            print(-1)
            return
        if k > 0:
            left[v] = P[p + 1]
            stack.append((p + 1, i, k))
        if size - k - 1 > 0:
            right[v] = P[p + 1 + k]
            stack.append((p + 1 + k, i + k + 1, size - k - 1))
    for v in range(1, N + 1):
        print(left[v], right[v])


main()
```

計算量：O(N)

## 間違えやすいところ

- 根の場所を毎回 `index` で探すと、O(N²) になります。

## 覚えておきたいこと

行きがけ順と通りがけ順があれば、**根で左右に分けて**木を元にもどせる。
