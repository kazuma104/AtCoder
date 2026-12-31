# ABC458 B - Count Adjacent Cells

[問題ページ](https://atcoder.jp/contests/abc458/tasks/abc458_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ある方向だけ数える**

## 問題の要約

H×W のマス目の、それぞれのマスについて、上下左右でとなり合うマスの個数を出力してください。

## 考え方

上は i > 0、下は i < H − 1、左は j > 0、右は j < W − 1 のときにあります。条件を足し合わせれば個数になります（True は 1）。

## 小さい例で確認

入力
```text
3 3
```

出力
```text
2 3 2
3 4 3
2 3 2
```

角は 2、辺は 3、中は 4 です。

## コード

```python
H, W = map(int, input().split())
for i in range(H):
    print(*[(i > 0) + (i < H - 1) + (j > 0) + (j < W - 1) for j in range(W)])
```

計算量：O(HW)

## 間違えやすいところ

- H = 1 や W = 1 のときは、「角は 2」とは限りません。

## 覚えておきたいこと

条件は**足すと個数**になる。
