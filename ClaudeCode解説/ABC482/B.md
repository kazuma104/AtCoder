# ABC482 B - Blank Bingo

[問題ページ](https://atcoder.jp/contests/abc482/tasks/abc482_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：12 本の列を全部調べる**

## 問題の要約

5×5 のマス目に印 `o` があります。縦・横・斜めのどれか 1 列を全部印にするために、あと何個必要か、最小を求めてください。

## 考え方

列は、横 5 本、縦 5 本、斜め 2 本の 12 本です。それぞれの、印のないマスの個数を数え、最小を取ります。

## 小さい例で確認

入力
```text
o....
.o...
.....
ooo..
....o
```

出力
```text
2
```

左上からの斜めは 1, 2, 5 番目に印があるので、あと 2 個です。

## コード

```python
S = [input() for _ in range(5)]
L = S + ["".join(c) for c in zip(*S)]
L.append("".join(S[i][i] for i in range(5)))
L.append("".join(S[i][4 - i] for i in range(5)))
print(min(t.count(".") for t in L))
```

計算量：O(1)

## 間違えやすいところ

- 斜めは 2 本あります。

## 覚えておきたいこと

縦・横・斜めを**文字列にそろえる**と、同じ調べ方ができる。
