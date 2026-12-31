# ABC210 A - Cabbages

[問題ページ](https://atcoder.jp/contests/abc210/tasks/abc210_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：途中から値段が変わる**

## 問題の要約

キャベツは 1 個 X 円で、A 個をこえた分は 1 個 Y 円です。N 個買う金額を求めてください。

## 考え方

- X 円で買うのは `min(N, A)` 個
- Y 円で買うのは `max(0, N − A)` 個

## 小さい例で確認

入力
```text
5 3 20 15
```

出力
```text
90
```

60 + 30 です。

## コード

```python
N, A, X, Y = map(int, input().split())
print(min(N, A) * X + max(0, N - A) * Y)
```

計算量：O(1)

## 間違えやすいところ

- N が A 以下のときに、マイナスの個数を掛けないようにします。

## 覚えておきたいこと

境目のある計算は **`min` と `max(0, …)`**。
