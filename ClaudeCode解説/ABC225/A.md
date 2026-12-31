# ABC225 A - Distinct Strings

[問題ページ](https://atcoder.jp/contests/abc225/tasks/abc225_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類の数で決まる**

## 問題の要約

3 文字の文字列を並べ替えてできる文字列は、何種類か求めてください。

## 考え方

文字の種類の数で決まります。

- 1 種類（aaa）：1 通り
- 2 種類（aab）：3 通り
- 3 種類（abc）：6 通り

`permutations` で全部作って、集合の大きさを数えても求まります。

## 小さい例で確認

入力
```text
aba
```

出力
```text
3
```

aab, aba, baa です。

## コード

```python
from itertools import permutations

print(len(set(permutations(input()))))
```

計算量：O(1)

## 間違えやすいところ

- 6 通りの中に、同じ文字列がまざることがあります。

## 覚えておきたいこと

並べ替えを全部作るのは `permutations`。
