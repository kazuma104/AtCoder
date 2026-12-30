# ABC200 C - Ringo's Favorite Numbers 2

[問題ページ](https://atcoder.jp/contests/abc200/tasks/abc200_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：余りが同じペア**

## 問題の要約

N 個の数から2つ選び、差が200の倍数になる組は何通りありますか。

- N ≤ 2×10^5

## 考え方

差が200の倍数 ⇔ **200で割った余りが同じ**、です。

余りごとに個数を数えます。c 個あれば、その中から2つ選ぶので `c × (c − 1) ÷ 2` 通りです。

## 小さい例で確認

入力
```text
4
200 400 5 205
```

出力
```text
2
```

(200, 400) と (5, 205) です。

## コード

```python
from collections import Counter

N = int(input())
count = Counter(int(a) % 200 for a in input().split())
print(sum(c * (c - 1) // 2 for c in count.values()))
```

計算量：O(N)

## 間違えやすいところ

- 全部のペアを調べると、約200億回になります。

## 覚えておきたいこと

差が m の倍数 = **m で割った余りが同じ**。
