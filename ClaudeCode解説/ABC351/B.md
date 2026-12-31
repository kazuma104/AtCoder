# ABC351 B - Spot the Difference

[問題ページ](https://atcoder.jp/contests/abc351/tasks/abc351_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：違う場所を探す**

## 問題の要約

N×N の文字の表が 2 つあり、1 か所だけ違います。その場所を求めてください。

- N ≤ 100

## 考え方

全部のマスをくらべ、違う場所を見つけたら出力します。

## 小さい例で確認

入力
```text
3
abc
def
ghi
abc
bef
ghi
```

出力
```text
2 1
```

2 行 1 列目が d と b です。

## コード

```python
N = int(input())
A = [input() for _ in range(N)]
B = [input() for _ in range(N)]
for i in range(N):
    for j in range(N):
        if A[i][j] != B[i][j]:
            print(i + 1, j + 1)
```

計算量：O(N²)

## 間違えやすいところ

- 行、列の順に、1 からの番号で出力します。

## 覚えておきたいこと

表の比較は 2 重の繰り返し。
