# ABC263 A - Full House

[問題ページ](https://atcoder.jp/contests/abc263/tasks/abc263_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の並びを見る**

## 問題の要約

5 枚のカードが、同じ数 3 枚と、別の同じ数 2 枚でできているなら `Yes`、違えば `No` を出力してください。

## 考え方

並べ替えると、`AAABB` か `AABBB` の形になります。数ごとの枚数を集めて、小さい順に並べたものが `[2, 3]` かを調べるのが簡単です。

## 小さい例で確認

入力
```text
1 2 1 2 1
```

出力
```text
Yes
```

1 が 3 枚、2 が 2 枚です。

## コード

```python
from collections import Counter

c = Counter(input().split())
print("Yes" if sorted(c.values()) == [2, 3] else "No")
```

計算量：O(1)

## 間違えやすいところ

- 種類が 2 つでも、4 枚と 1 枚なら `No` です。

## 覚えておきたいこと

手札の形は、**枚数の並び**で調べる。
