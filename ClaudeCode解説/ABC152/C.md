# ABC152 C - Low Elements

[問題ページ](https://atcoder.jp/contests/abc152/tasks/abc152_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：今までの最小**

## 問題の要約

順列 P で、「それより左の全部の数以下」である数は何個ありますか。

- N ≤ 2×10^5

## 考え方

左から順に見て、**今までの最小値**を持っておきます。

P_i が今までの最小値以下なら、条件を満たします。そのとき最小値も更新します。

## 小さい例で確認

入力
```text
5
3 5 2 4 1
```

出力
```text
3
```

3, 2, 1 の3個です。

## コード

```python
N = int(input())
P = list(map(int, input().split()))
smallest = N + 1
count = 0
for p in P:
    if p <= smallest:
        count += 1
        smallest = p
print(count)
```

計算量：O(N)

## 間違えやすいところ

- 毎回左の全部とくらべると O(N²) です。

## 覚えておきたいこと

「今までの全部より小さい」は、**今までの最小**1つとくらべる。
