# ABC477 B - Standing Outliers

[問題ページ](https://atcoder.jp/contests/abc477/tasks/abc477_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：他の人全員との距離**

## 問題の要約

数直線の上に N 人がいます。ほかの全員との距離が D 以上の人の、人数と番号を出力してください。

- N ≤ 100

## 考え方

1 人ずつ、自分以外の全員との距離を調べます。1 万回で済みます。

## 小さい例で確認

入力
```text
4 3
1 5 7 10
```

出力
```text
2
1 4
```

5 と 7 は距離が 2 なのでだめです。

## コード

```python
N, D = map(int, input().split())
X = list(map(int, input().split()))
P = [i + 1 for i in range(N)
     if all(abs(X[i] - X[j]) >= D for j in range(N) if j != i)]
print(len(P))
print(*P)
```

計算量：O(N²)

## 間違えやすいところ

- 自分自身との距離 0 を、除いて調べます。

## 覚えておきたいこと

「自分以外の全員」は `if j != i` をつける。
