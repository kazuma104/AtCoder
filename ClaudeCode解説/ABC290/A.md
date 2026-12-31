# ABC290 A - Contest Result

[問題ページ](https://atcoder.jp/contests/abc290/tasks/abc290_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：解いた問題の点を足す**

## 問題の要約

N 問の配点と、解いた M 問の番号があります。合計点を求めてください。

## 考え方

番号から配点を取り出して足します。

## 小さい例で確認

入力
```text
3 2
10 20 30
1 3
```

出力
```text
40
```

10 + 30 です。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
print(sum(A[int(b) - 1] for b in input().split()))
```

計算量：O(N)

## 間違えやすいところ

- 番号は 1 から始まります。

## 覚えておきたいこと

番号の列でリストを引くときは**1 を引く**。
