# ABC137 C - Green Bin

[問題ページ](https://atcoder.jp/contests/abc137/tasks/abc137_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えてそろえる**

## 問題の要約

長さ10の文字列が N 個あります。並べ替えて同じになる（アナグラム）組の個数を求めてください。

- N ≤ 10^5

## 考え方

文字列の中の文字を**アルファベット順に並べる**と、アナグラム同士は全く同じ文字列になります。

だから、並べ替えた文字列ごとに個数を数えます。同じものが c 個あれば、組は `c×(c−1)÷2` 個です。

コードでは、1つずつ見ながら「今までに同じものが何個あったか」を足しています。

## 小さい例で確認

入力
```text
3
abcdefghij
jihgfedcba
aaaaaaaaaa
```

出力
```text
1
```

1つ目と2つ目は、並べ替えると同じです。

## コード

```python
import sys
from collections import Counter
input = sys.stdin.readline

N = int(input())
count = Counter()
ans = 0
for _ in range(N):
    key = "".join(sorted(input().strip()))
    ans += count[key]
    count[key] += 1
print(ans)
```

計算量：O(N)（長さは10で一定）

## 間違えやすいところ

- 全部の組を比べると約50億回になります。

## 覚えておきたいこと

「同じとみなすもの」は、**決まった形に直して**辞書で数える。
