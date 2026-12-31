# ABC449 B - Deconstruct Chocolate

[問題ページ](https://atcoder.jp/contests/abc449/tasks/abc449_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：今の大きさを持つ**

## 問題の要約

H×W のチョコレートがあります。`1 R` は下の R 行、`2 C` は右の C 列を食べます。食べる個数を、そのたびに出力してください。

## 考え方

今の行数 H と列数 W だけ持てば十分です。

- 下の R 行：`R × W` 個食べて、H を R 減らす
- 右の C 列：`H × C` 個食べて、W を C 減らす

## 小さい例で確認

入力
```text
5 6 2
1 2
2 3
```

出力
```text
12
9
```

2 × 6 の後、残り 3 行の 3 列です。

## コード

```python
H, W, Q = map(int, input().split())
for _ in range(Q):
    t, x = map(int, input().split())
    if t == 1:
        print(x * W)
        H -= x
    else:
        print(H * x)
        W -= x
```

計算量：O(Q)

## 間違えやすいところ

- 最初の大きさではなく、今の大きさを使います。

## 覚えておきたいこと

長方形のままなら、**縦と横だけ**を持てばよい。
