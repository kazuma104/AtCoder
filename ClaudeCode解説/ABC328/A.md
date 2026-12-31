# ABC328 A - Not Too Hard

[問題ページ](https://atcoder.jp/contests/abc328/tasks/abc328_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：X 以下だけ足す**

## 問題の要約

N 問の配点のうち、X 以下のものの合計を求めてください。

## 考え方

条件に合うものだけを足します。

## 小さい例で確認

入力
```text
6 200
100 675 201 200 199 328
```

出力
```text
499
```

100 + 200 + 199 です。

## コード

```python
N, X = map(int, input().split())
print(sum(s for s in map(int, input().split()) if s <= X))
```

計算量：O(N)

## 間違えやすいところ

- ちょうど X のものも足します。

## 覚えておきたいこと

条件つきの合計は `sum(x for x in 列 if 条件)`。
