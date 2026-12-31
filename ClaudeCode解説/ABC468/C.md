# ABC468 C - Between P and Q

[問題ページ](https://atcoder.jp/contests/abc468/tasks/abc468_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辞書順で何番目かを計算して引く**

## 問題の要約

1〜N の並べ替え P と Q があります。辞書順で P より大きく、Q より小さい並べ替えの個数を求めてください。

- N ≤ 10

## 考え方

P と Q が「辞書順で何番目か」が分かれば、間にあるのは `（Q の番号） − （P の番号） − 1` 個です。P が Q 以上なら 0 個です。

### 何番目か

前から順に、「その場所に、もっと小さい数を置いたもの」の個数を足します。

場所 i で、まだ使っていない数のうち P_i より小さいものが c 個なら、残りの `N − 1 − i` 個は自由なので、`c × (N − 1 − i)!` 個が、P より前にあります。

## 小さい例で確認

入力
```text
3
1 3 2
3 1 2
```

出力
```text
2
```

(2, 1, 3) と (2, 3, 1) です。

## コード

```python
from math import factorial


def number(P):  # 辞書順で、前にいくつあるか
    n = len(P)
    total = 0
    for i in range(n):
        smaller = sum(x < P[i] for x in P[i + 1:])
        total += smaller * factorial(n - 1 - i)
    return total


N = int(input())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
print(max(0, number(Q) - number(P) - 1))
```

計算量：O(N²)

## 間違えやすいところ

- P が Q より大きいときや同じとき、答えは 0 です。

## 覚えておきたいこと

辞書順の番号は、**前から順に「小さい数を置いた場合」の階乗**を足す。
