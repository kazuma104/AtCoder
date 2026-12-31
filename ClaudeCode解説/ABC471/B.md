# ABC471 B - Survey Tabulation

[問題ページ](https://atcoder.jp/contests/abc471/tasks/abc471_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小文字にそろえて数える**

## 問題の要約

N 個の回答があります。大文字と小文字を区別しないとき、同じ回答をした人数の最大を求めてください。

## 考え方

全部小文字にそろえてから、一番多いものの個数を数えます。

## 小さい例で確認

入力
```text
4
AtCoder
Python
ATCODER
atcoder
```

出力
```text
3
```

3 つは同じ回答です。

## コード

```python
N = int(input())
S = [input().lower() for _ in range(N)]
print(max(S.count(s) for s in S))
```

計算量：O(N²)

## 間違えやすいところ

- 先頭だけでなく、全部の文字をそろえます。

## 覚えておきたいこと

大文字小文字を区別しないときは、**`lower()` でそろえる**。
