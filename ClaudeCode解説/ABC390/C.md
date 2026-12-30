# ABC390 C - Paint to make a rectangle

[問題ページ](https://atcoder.jp/contests/abc390/tasks/abc390_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：黒をちょうど囲む長方形を調べる**

## 問題の要約

H×W のマスが、黒 `#`、白 `.`、まだ `?` のどれかです。`?` を塗って、黒いマス全体を1つの長方形にできますか。

- H, W ≤ 1000

## 考え方

黒いマスは全部、長方形の中に入っていなければなりません。だから、長方形は、黒いマスを**ちょうど囲む一番小さい長方形**を含みます。

大きくすると、白いマスが入ってしまうだけなので、一番小さい長方形だけを調べればよいです。その中に `.` が1つもなければ、`?` を全部黒に塗って `Yes` です。外の `?` は白に塗ります。

## 小さい例で確認

入力
```text
3 5
.#?#.
.?#?.
?...?
```

出力
```text
Yes
```

1〜2行目、2〜4列目の長方形です。

## コード

```python
H, W = map(int, input().split())
S = [input() for _ in range(H)]
rows = [i for i in range(H) if "#" in S[i]]
left = min(S[i].index("#") for i in rows)
right = max(S[i].rindex("#") for i in rows)
ok = all("." not in S[i][left:right + 1] for i in range(rows[0], rows[-1] + 1))
print("Yes" if ok else "No")
```

計算量：O(HW)

## 間違えやすいところ

- 黒が1つもない行が、間にあってもかまいません（全部 `?` なら塗れる）。

## 覚えておきたいこと

「全体が長方形」は、**ちょうど囲む長方形**の中だけを調べる。
