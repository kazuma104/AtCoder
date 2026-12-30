# ABC397 C - Variety Split Easy

[問題ページ](https://atcoder.jp/contests/abc397/tasks/abc397_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左から、右からの種類数を先に求める**

## 問題の要約

数列 A を1か所で2つに分けます。それぞれに含まれる数の種類数の和の、最大を求めてください。

- N ≤ 3×10^5

## 考え方

分ける場所を全部試します。

- `left[i]` = 先頭から i 個の種類数。左から順に集合に入れて、大きさを記録する
- 右側も、右から順に集合に入れて、大きさを記録する

分ける場所ごとに、2つを足した最大が答えです。

## 小さい例で確認

入力
```text
5
3 1 4 1 5
```

出力
```text
5
```

(3,1,4) と (1,5) で 3 + 2 = 5 です。

## コード

```python
def kinds(A):  # 先頭から 1 個、2 個、… の種類数
    seen = set()
    result = []
    for a in A:
        seen.add(a)
        result.append(len(seen))
    return result


N = int(input())
A = list(map(int, input().split()))
left = kinds(A)
right = kinds(A[::-1])[::-1]  # right[i] = i 番目から最後までの種類数
print(max(left[i] + right[i + 1] for i in range(N - 1)))
```

計算量：O(N)

## 間違えやすいところ

- 分けるたびに数え直すと、N² 回になります。

## 覚えておきたいこと

1か所で分ける問題は、**左からの結果と、右からの結果**を先に作る。
