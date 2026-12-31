# ABC330 A - Counting Passes

[問題ページ](https://atcoder.jp/contests/abc330/tasks/abc330_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：L 点以上を数える**

## 問題の要約

N 人の点数のうち、L 点以上の人数を求めてください。

## 考え方

条件に合うものを数えます。

## 小さい例で確認

入力
```text
5 60
60 20 100 90 40
```

出力
```text
3
```

60, 100, 90 です。

## コード

```python
N, L = map(int, input().split())
print(sum(a >= L for a in map(int, input().split())))
```

計算量：O(N)

## 間違えやすいところ

- ちょうど L 点も合格です。

## 覚えておきたいこと

個数は `sum(条件 for …)`。
