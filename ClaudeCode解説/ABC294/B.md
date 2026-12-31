# ABC294 B - ASCII Art

[問題ページ](https://atcoder.jp/contests/abc294/tasks/abc294_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数を文字に直す**

## 問題の要約

H×W の表の、0 を `.` に、1〜26 を A〜Z に変えて出力してください。

## 考え方

`".ABC…Z"` という文字列を作ると、数 a に対応する文字は、ちょうど a 番目（0 から数える）になります。

## 小さい例で確認

入力
```text
2 3
0 1 2
0 0 3
```

出力
```text
.AB
..C
```

0 は `.`、1 は A です。

## コード

```python
T = ".ABCDEFGHIJKLMNOPQRSTUVWXYZ"
H, W = map(int, input().split())
for _ in range(H):
    print("".join(T[int(a)] for a in input().split()))
```

計算量：O(HW)

## 間違えやすいところ

- 出力では、文字の間に空白を入れません。

## 覚えておきたいこと

数と文字の対応は、**文字列を表として使う**。
