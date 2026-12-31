# ABC414 A - Streamer Takahashi

[問題ページ](https://atcoder.jp/contests/abc414/tasks/abc414_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：範囲に全部入るか**

## 問題の要約

L 時から R 時まで配信します。N 人のリスナーは X_i 時から Y_i 時まで見られます。最初から最後まで見られる人数を求めてください。

## 考え方

`X ≤ L` かつ `R ≤ Y` の人を数えます。

## 小さい例で確認

入力
```text
5 19 22
17 23
20 23
19 22
0 23
12 20
```

出力
```text
3
```

1, 3, 4 人目です。

## コード

```python
N, L, R = map(int, input().split())
ans = 0
for _ in range(N):
    X, Y = map(int, input().split())
    if X <= L and R <= Y:
        ans += 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 一部だけ重なる人は数えません。

## 覚えておきたいこと

範囲が中に入る条件は、**両はしをくらべる**。
