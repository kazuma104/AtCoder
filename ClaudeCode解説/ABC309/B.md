# ABC309 B - Rotate

[問題ページ](https://atcoder.jp/contests/abc309/tasks/abc309_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：外側を1周する順に並べる**

## 問題の要約

N×N の表の、一番外側のマスだけを、時計回りに 1 つずつずらして出力してください。

- N ≤ 100

## 考え方

外側のマスの場所を、左上から時計回りに 1 周分並べたリスト P を作ります。

それぞれのマスには、1 つ前のマスの数が入ります。Python では `P[−1]` が最後のマスになるので、`P[k]` に `P[k − 1]` の数を入れるだけで、輪のつなぎ目も正しく動きます。

## 小さい例で確認

入力
```text
4
0101
1101
1111
0000
```

出力
```text
1010
1101
0111
0001
```

外側だけが 1 つずつ動きます。

## コード

```python
N = int(input())
A = [input() for _ in range(N)]
P = []
for i in range(N - 1):
    P.append((0, i))
for i in range(N - 1):
    P.append((i, N - 1))
for i in range(N - 1, 0, -1):
    P.append((N - 1, i))
for i in range(N - 1, 0, -1):
    P.append((i, 0))
B = [list(row) for row in A]
for k in range(len(P)):
    x, y = P[k]
    a, b = P[k - 1]
    B[x][y] = A[a][b]
for row in B:
    print("".join(row))
```

計算量：O(N²)

## 間違えやすいところ

- もとの表を直接書きかえると、前の値が消えてしまいます。別の表に書きます。

## 覚えておきたいこと

1 周する処理は、**通る順の場所をリストにする**。
