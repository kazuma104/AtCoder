# ABC455 E - Unbalanced ABC Substrings

[問題ページ](https://atcoder.jp/contests/abc455/tasks/abc455_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：等しいものを引き、引きすぎをもどす**

## 問題の要約

A, B, C からなる文字列 S の部分文字列（続いた部分）のうち、A, B, C の個数が3つとも違うものの個数を求めてください。

- N ≤ 2×10^5

## 考え方

「3つとも違う」を直接数えるのはむずかしいので、逆に、「どれか2つが同じ」ものを全部から引きます。

- P = 「A = B」の個数 + 「B = C」の個数 + 「C = A」の個数
- E = 「A = B = C」の個数

2つだけが同じものは P の中で1回、3つとも同じものは **3 回**数えられています。1回だけ引きたいので、

```
答え = 全部 − （P − 2 E）
```

### 「A = B」の部分文字列

左からの（A の個数 − B の個数）を順に計算すると、部分文字列で同じ個数になるのは、はしの2か所で値が同じときです。値ごとの出てきた回数を**辞書**で数えます。3つとも同じ場合は、2つの差の組を使います。

## 小さい例で確認

入力
```text
4
AABB
```

出力
```text
2
```

A が 0〜2 個、B が 0〜2 個、C は 0 個です。AAB と ABB だけが、3 つとも違います。

## コード

```python
N = int(input())
S = input()


def pairs(values):  # 同じ値の組の個数
    count = {}
    total = 0
    for v in values:
        c = count.get(v, 0)
        total += c
        count[v] = c + 1
    return total


a = b = c = 0
history = [(0, 0, 0)]
for x in S:
    if x == "A":
        a += 1
    elif x == "B":
        b += 1
    else:
        c += 1
    history.append((a, b, c))
two = pairs([a - b for a, b, c in history])
two += pairs([b - c for a, b, c in history])
two += pairs([c - a for a, b, c in history])
three = pairs([(a - b, b - c) for a, b, c in history])
print(N * (N + 1) // 2 - two + 2 * three)
```

計算量：O(N)

## 間違えやすいところ

- どちらも 0 個のときも、「同じ」に入ります。

## 覚えておきたいこと

「全部違う」は、**同じものを引いて、引きすぎをもどす**（包除原理）。
