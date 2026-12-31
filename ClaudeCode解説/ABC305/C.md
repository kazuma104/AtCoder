# ABC305 C - Snuke the Cookie Picker

[問題ページ](https://atcoder.jp/contests/abc305/tasks/abc305_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長方形の中の「.」を探す**

## 問題の要約

H×W のマスに、縦横2マス以上の長方形の形にクッキーが置かれていましたが、1枚食べられました。食べられたクッキーの場所を答えてください。

- H, W ≤ 500

## 考え方

残ったクッキー（#）の、一番上・一番下の行と、一番左・一番右の列を求めます。

長方形は縦も横も2マス以上なので、1枚なくなっても、この範囲は**元の長方形と同じ**です。

だから、この範囲の中にある「.」が答えです。

## 小さい例で確認

入力
```text
5 6
......
..#.#.
..###.
..###.
......
```

出力
```text
2 4
```

2〜4行、3〜5列の中の「.」です。

## コード

```python
H, W = map(int, input().split())
S = [input() for _ in range(H)]
cookies = [(i, j) for i in range(H) for j in range(W) if S[i][j] == "#"]
top = min(i for i, j in cookies)
bottom = max(i for i, j in cookies)
left = min(j for i, j in cookies)
right = max(j for i, j in cookies)
for i in range(top, bottom + 1):
    for j in range(left, right + 1):
        if S[i][j] == ".":
            print(i + 1, j + 1)
```

計算量：O(HW)

## 間違えやすいところ

- 角のクッキーが食べられていても、この方法で見つかります。

## 覚えておきたいこと

長方形は、**上下左右の端**を求めれば決まる。
