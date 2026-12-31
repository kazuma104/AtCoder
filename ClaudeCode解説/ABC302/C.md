# ABC302 C - Almost Equal

[問題ページ](https://atcoder.jp/contests/abc302/tasks/abc302_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ方を全部試す**

## 問題の要約

長さ M の違う文字列が N 個あります。並べ替えて、隣同士がちょうど1文字だけ違うようにできるか判定してください。

- N ≤ 8、M ≤ 5

## 考え方

N は多くても8なので、並べ方は `8!` = 40320 通りです。`itertools.permutations` で全部試します。

隣同士をくらべて、違う文字の個数がどれもちょうど1なら Yes です。

## 小さい例で確認

入力
```text
4 4
bbed
abcd
abed
fbed
```

出力
```text
Yes
```

abcd, abed, bbed, fbed の順です。

## コード

```python
from itertools import permutations

N, M = map(int, input().split())
S = [input() for _ in range(N)]


def near(a, b):
    return sum(x != y for x, y in zip(a, b)) == 1


ok = any(all(near(p[i], p[i + 1]) for i in range(N - 1)) for p in permutations(S))
print("Yes" if ok else "No")
```

計算量：O(N! × NM)

## 間違えやすいところ

- 文字列は全部違うので、「違う文字が 0 個」になることはありません。

## 覚えておきたいこと

個数が8以下なら、**並べ方を全部試す**。
