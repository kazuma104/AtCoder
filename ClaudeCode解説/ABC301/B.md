# ABC301 B - Fill the Gaps

[問題ページ](https://atcoder.jp/contests/abc301/tasks/abc301_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間を1ずつうめる**

## 問題の要約

となり同士が違う列 A があります。となりとの差が 1 になるように、間の数を 1 ずつうめた列を出力してください。

- N ≤ 100、A_i ≤ 100

## 考え方

今の値から次の値まで、1 ずつ増やすか減らすかして、通った数を全部加えます。

## 小さい例で確認

入力
```text
4
2 5 1 2
```

出力
```text
2 3 4 5 4 3 2 1 2
```

2 から 5、5 から 1、1 から 2 へ進みます。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
ans = [A[0]]
for a in A[1:]:
    while ans[-1] != a:
        ans.append(ans[-1] + (1 if ans[-1] < a else -1))
print(*ans)
```

計算量：O(N × 値の大きさ)

## 間違えやすいところ

- 同じ数を 2 回続けて入れないようにします。

## 覚えておきたいこと

目標まで 1 ずつ近づけるのは `while`。
