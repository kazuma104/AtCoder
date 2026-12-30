# ABC135 F - Strings of Eternity

[問題ページ](https://atcoder.jp/contests/abc135/tasks/abc135_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：KMP法 + 輪の上の最長**

## 問題の要約

文字列 s を好きなだけつなげた文字列の中に、t を i 個つなげた文字列が現れるとき、i の最大値を求めてください。いくらでも大きくできるなら −1 です。

- |s|, |t| ≤ 5×10^5

## 考え方

### ① t が現れる位置を探す

s を何度もつなげた文字列で、位置 p から t が始まるかを調べます。s の繰り返しなので、p は 0〜|s|−1 だけでよいです。

普通に比べると |s|×|t| 回かかるので、**KMP法**を使います。t の「先頭と末尾が一致する長さ」の表を作っておき、途中で違う文字に当たったとき、最初からやり直さずに済ませます。

### ② つなげられる長さ

位置 p で一致したら、次は `(p + |t|) を |s| で割った余り` の位置で一致すれば、もう1つつなげられます。

p → p+|t| とたどると、位置はいくつかの**輪**に分かれます。

- 輪の全部で一致している → いくらでも続けられるので −1
- そうでない → 一致しない位置から出発して1周し、連続して一致する最大の長さを数える

## 小さい例で確認

入力
```text
abab
ab
```

出力
```text
-1
```

s をつなげると ababab... となり、ab はいくらでも続きます。

## コード

```python
s = input()
t = input()
n, m = len(s), len(t)

# fail[i] = t の先頭 i 文字で、先頭と末尾が一致する最大の長さ
fail = [0] * (m + 1)
j = 0
for i in range(1, m):
    while j > 0 and t[i] != t[j]:
        j = fail[j]
    if t[i] == t[j]:
        j += 1
    fail[i + 1] = j

# match[p] = s の繰り返しの位置 p から、t が始まるか
match = [False] * n
j = 0
text = s * ((n + m) // n + 1)
for i in range(n + m - 1):
    c = text[i]
    while j > 0 and (j == m or c != t[j]):
        j = fail[j]
    if j < m and c == t[j]:
        j += 1
    if j == m:
        match[(i - m + 1) % n] = True


def solve():
    best = 0
    seen = [False] * n
    for start in range(n):
        if match[start] or seen[start]:
            continue
        # 一致しない位置から出発して、輪を1周する
        length = 0
        p = start
        while not seen[p]:
            seen[p] = True
            length = length + 1 if match[p] else 0
            best = max(best, length)
            p = (p + m) % n
    # 調べていない位置があれば、輪の全部で一致している
    return best if all(seen) else -1


print(solve())
```

計算量：O(|s| + |t|)

## 間違えやすいところ

- t が s より長いこともあります。s を十分な長さまで繰り返します。

## 覚えておきたいこと

文字列の検索は **KMP法**。繰り返しの構造は**輪**として考える。
