# ABC421 A - Misdelivery

[問題ページ](https://atcoder.jp/contests/abc421/tasks/abc421_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部屋の人の名前**

## 問題の要約

N 個の部屋に住む人の名前があります。X 号室の人が Y なら `Yes`、違えば `No` を出力してください。

## 考え方

リストに入れて、X − 1 番目をくらべます。

## 小さい例で確認

入力
```text
3
sato
suzuki
takahashi
3 takahashi
```

出力
```text
Yes
```

3 号室です。

## コード

```python
N = int(input())
S = [input() for _ in range(N)]
X, Y = input().split()
print("Yes" if S[int(X) - 1] == Y else "No")
```

計算量：O(N)

## 間違えやすいところ

- 名前がどこかにあるかではなく、X 号室かを調べます。

## 覚えておきたいこと

番号は 1 を引く。
