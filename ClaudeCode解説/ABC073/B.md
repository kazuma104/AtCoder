# ABC073 B - Theater

[問題ページ](https://atcoder.jp/contests/abc073/tasks/abc073_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：区間の人数を足す**

## 問題の要約

N 組の団体が、それぞれ席 l_i から r_i まで座っています（重なりはない）。座っている人数の合計を求めてください。

## 考え方

1 つの団体の人数は `r − l + 1` 人です。重ならないので、足すだけです。

## 小さい例で確認

入力
```text
1
24 30
```

出力
```text
7
```

30 − 24 + 1 = 7 です。

## コード

```python
N = int(input())
ans = 0
for _ in range(N):
    l, r = map(int, input().split())
    ans += r - l + 1
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 両はしを含むので、1 を足します。

## 覚えておきたいこと

l から r までの個数は `r − l + 1`。
