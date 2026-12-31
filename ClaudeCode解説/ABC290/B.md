# ABC290 B - Qual B

[問題ページ](https://atcoder.jp/contests/abc290/tasks/abc290_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先着 K 人**

## 問題の要約

順位の順に、決勝に出たいか（`o`）出たくないか（`x`）の文字列があります。`o` の人のうち、上位 K 人だけを `o`、ほかを `x` にした文字列を出力してください。

## 考え方

先頭から見て、`o` が来たら、残りの K があれば `o` にして 1 減らします。それ以外は `x` です。

## 小さい例で確認

入力
```text
5 2
oxoox
```

出力
```text
oxoxx
```

3 人目の o は通りません。

## コード

```python
N, K = map(int, input().split())
ans = ""
for c in input():
    if c == "o" and K > 0:
        ans += "o"
        K -= 1
    else:
        ans += "x"
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 上から K 番目までの人ではなく、`o` の人の中の K 人です。

## 覚えておきたいこと

先着の問題は、**残りの数を減らしていく**。
