# ABC008 B - 投票

[問題ページ](https://atcoder.jp/contests/abc008/tasks/abc008_2) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞書で数える**

## 問題の要約

N 人が、リーダーにしたい人の名前を書きました。一番多く書かれた名前を出力してください（何人かいるなら、だれでもよい）。

- N ≤ 50

## 考え方

名前ごとに、書かれた回数を数えます。「名前 → 回数」の対応を覚えるには**辞書**を使います。

Python には、数えるための `Counter` があります。`most_common(1)` は、一番多いものを `[(名前, 回数)]` の形で返します。

## 小さい例で確認

入力
```text
3
taro
jiro
taro
```

出力
```text
taro
```

taro が 2 票、jiro が 1 票です。

## コード

```python
from collections import Counter

N = int(input())
votes = Counter(input() for _ in range(N))
print(votes.most_common(1)[0][0])
```

計算量：O(N)

## 間違えやすいところ

- 出力するのは、回数ではなく名前です。

## 覚えておきたいこと

種類ごとに数えるときは、`Counter`（辞書）を使う。
