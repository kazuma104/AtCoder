# ABC225 F - String Cards

[問題ページ](https://atcoder.jp/contests/abc225/tasks/abc225_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べる順番を決めてから後ろからDP**

## 問題の要約

N 個の文字列から、ちょうど K 個を選んで好きな順につなげます。できる文字列のうち、辞書順で最小のものを求めてください。

- N, 文字数 ≤ 50

## 考え方

### 並べる順番

選ぶものが決まっているとき、2つの文字列 a, b は、`a + b < b + a` なら a を先にするのが良いことが知られています。だから、最初に全体をこの順番で並べておけば、選んだ後はその順のままつなげばよいです。

### DP は後ろから

前から DP をすると、「途中まで小さい文字列」が最後まで最善とは限りません（長さが違うと、続きで逆転するから）。

**後ろから**作れば大丈夫です。後ろの部分が小さいほど、前に同じものを付けた全体も小さくなります。

`dp[k]` = 今までに見た（後ろの方の）文字列から k 個選んでつなげた最小の文字列

```
dp[k] = min( dp[k],  s + dp[k−1] )
```

## 小さい例で確認

入力
```text
3 2
a
b
ab
```

出力
```text
aab
```

"a" と "ab" で "aab" です。

## コード

```python
from functools import cmp_to_key

N, K = map(int, input().split())
S = [input() for _ in range(N)]
S.sort(key=cmp_to_key(lambda a, b: -1 if a + b < b + a else 1))

BIG = "~"  # 英小文字より大きい文字
dp = [""] + [BIG] * K
for s in reversed(S):
    for k in range(K, 0, -1):
        if dp[k - 1] != BIG:
            dp[k] = min(dp[k], s + dp[k - 1])
print(dp[K])
```

計算量：O(NK × 文字の合計)

## 間違えやすいところ

- 普通の辞書順で並べると、"b" と "ba" のような場合に間違えます（"bab" より "bba" は大きい）。

## 覚えておきたいこと

つなげる順番は **a+b と b+a をくらべる**。辞書順の DP は**後ろから**。
