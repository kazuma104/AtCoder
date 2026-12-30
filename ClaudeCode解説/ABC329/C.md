# ABC329 C - Count xxx

[問題ページ](https://atcoder.jp/contests/abc329/tasks/abc329_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字ごとに、一番長い続きを調べる**

## 問題の要約

文字列 S の部分文字列（連続した部分）で、1種類の文字だけでできているものは、何種類ありますか。

- N ≤ 2×10^5

## 考え方

文字 a だけでできた文字列は、「a, aa, aaa, …」と、**長さ**だけで区別できます。

S の中で a が一番長く続く長さが L なら、長さ 1〜L の L 種類が、全部部分文字列として現れます。それより長いものは現れません。

だから、文字ごとに「一番長く続く長さ」を求めて、合計すれば答えです。

## 小さい例で確認

入力
```text
6
aaabaa
```

出力
```text
4
```

a, aa, aaa, b の4種類です。

## コード

```python
N = int(input())
S = input()
longest = {}
run = 0
for i, c in enumerate(S):
    if i > 0 and S[i - 1] == c:
        run += 1
    else:
        run = 1
    longest[c] = max(longest.get(c, 0), run)
print(sum(longest.values()))
```

計算量：O(N)

## 間違えやすいところ

- 同じ文字列は、場所が違っても1種類と数えます。

## 覚えておきたいこと

同じ文字の続きは、**文字と長さ**だけで決まる。
