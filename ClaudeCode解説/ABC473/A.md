# ABC473 A - Second Half Sum

[問題ページ](https://atcoder.jp/contests/abc473/tasks/abc473_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：後ろ半分の合計**

## 問題の要約

長さ N（偶数）の列の、後ろ半分の合計を求めてください。

## 考え方

後ろ半分は `A[N // 2:]` です。

## 小さい例で確認

入力
```text
4
1 2 3 4
```

出力
```text
7
```

3 + 4 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(sum(A[N // 2:]))
```

計算量：O(N)

## 間違えやすいところ

- `N / 2` は小数になるので、場所には使えません。

## 覚えておきたいこと

半分は `N // 2`。
