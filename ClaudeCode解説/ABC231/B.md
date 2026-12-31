# ABC231 B - Election

[問題ページ](https://atcoder.jp/contests/abc231/tasks/abc231_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番多い名前**

## 問題の要約

N 人が候補者の名前を書きました。得票数が一番多い名前を出力してください（必ず 1 人に決まる）。

- N ≤ 100

## 考え方

`Counter` で名前ごとの票を数え、`most_common(1)` で一番多いものを取り出します。

## 小さい例で確認

入力
```text
5
snuke
snuke
takahashi
takahashi
takahashi
```

出力
```text
takahashi
```

3 票で一番多いです。

## コード

```python
from collections import Counter

N = int(input())
c = Counter(input() for _ in range(N))
print(c.most_common(1)[0][0])
```

計算量：O(N)

## 間違えやすいところ

- 票の数ではなく、名前を出力します。

## 覚えておきたいこと

種類ごとに数えるのは `Counter`。
