# ABC182 D - Wandering

[問題ページ](https://atcoder.jp/contests/abc182/tasks/abc182_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和の累積**

## 問題の要約

ロボットが、1回目は A_1、2回目は A_1, A_2、3回目は A_1, A_2, A_3、……と順に進みます。途中も含めた座標の最大値を求めてください。

- N ≤ 2×10^5

## 考え方

全部の動きを1つずつ行うと、約200億回になります。

i 回目の動作は、次の3つの値があれば計算できます。

- `position`：動作を始める場所
- `prefix`：A_1 + ... + A_i（1回の動作で進む合計）
- `highest`：その動作の途中で一番遠くなる所（累積和の、今までの最大）

i 回目の途中の最大は `position + highest` です。終わったら `position` に `prefix` を足します。

## 小さい例で確認

入力
```text
3
2 -1 -2
```

出力
```text
5
```

2 → 4, 3 → 5, 4, 2 と動き、最大は 5 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
position = prefix = highest = 0
best = 0
for a in A:
    prefix += a
    highest = max(highest, prefix)
    best = max(best, position + highest)
    position += prefix
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 動作の終わりだけを見ると、途中の最大を見逃します。

## 覚えておきたいこと

繰り返しの動作は、**「合計」と「途中の最大」**にまとめる。
