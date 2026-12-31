# ABC398 B - Full House 3

[問題ページ](https://atcoder.jp/contests/abc398/tasks/abc398_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：枚数の多い順に2種類**

## 問題の要約

7 枚のカードから 5 枚を選んで、フルハウス（同じ数 3 枚と、別の同じ数 2 枚）にできるなら `Yes`、できないなら `No` を出力してください。

## 考え方

数ごとの枚数を、多い順に並べます。1 番多いものが 3 枚以上、2 番目が 2 枚以上なら作れます。

## 小さい例で確認

入力
```text
6 13 6 1 1 6 13
```

出力
```text
Yes
```

6 が 3 枚、13 が 2 枚です。

## コード

```python
from collections import Counter

c = sorted(Counter(input().split()).values(), reverse=True)
print("Yes" if len(c) >= 2 and c[0] >= 3 and c[1] >= 2 else "No")
```

計算量：O(1)

## 間違えやすいところ

- 全部同じ数のときは、2 番目がありません。

## 覚えておきたいこと

手札の判定は、**枚数を多い順**に並べる。
