# ABC107 B - Grid Compression

[問題ページ](https://atcoder.jp/contests/abc107/tasks/abc107_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残す行と列を選ぶ**

## 問題の要約

`#` と `.` のマス目から、全部 `.` の行と列を取り除いて詰めたものを出力してください。

- H, W ≤ 100

## 考え方

`.` だけの行や列を取り除いても、`#` はなくなりません。だから、残る行と列は、**最初の状態で `#` がある行と列**です。

先に残す行と列の番号を集め、その組み合わせだけを出力します。

## 小さい例で確認

入力
```text
4 4
##.#
....
##.#
.#.#
```

出力
```text
###
###
.##
```

2 行目と 3 列目がなくなります。

## コード

```python
H, W = map(int, input().split())
a = [input() for _ in range(H)]
rows = [i for i in range(H) if "#" in a[i]]
cols = [j for j in range(W) if any(a[i][j] == "#" for i in range(H))]
for i in rows:
    print("".join(a[i][j] for j in cols))
```

計算量：O(HW)

## 間違えやすいところ

- 消しながら進めると、番号がずれて間違えやすくなります。

## 覚えておきたいこと

消す代わりに、**残すものの番号を集める**。
