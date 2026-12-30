# ABC419 D - Substr Swap

[問題ページ](https://atcoder.jp/contests/abc419/tasks/abc419_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：入れかえた回数の偶奇だけを数える**

## 問題の要約

長さ N の文字列 S, T があります。M 回、「S と T の L〜R 文字目を入れかえる」操作をした後の S を求めてください。

- N ≤ 5×10^5、M ≤ 2×10^5

## 考え方

i 文字目は、S_i と T_i の間で入れかわるだけです。入れかえた回数が偶数ならもとのまま、奇数なら逆です。

場所ごとの回数は、**いもす法**で求めます。L に +1、R + 1 に −1 を書いて、左から足していきます。回数が奇数の場所だけ、T の文字を出力します。

## 小さい例で確認

入力
```text
5 3
apple
lemon
2 4
1 5
5 5
```

出力
```text
lpple
```

2〜4 文字目は2回、1 文字目は1回、5 文字目は2回入れかわります。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
S = input().strip()
T = input().strip()
change = [0] * (N + 2)
for _ in range(M):
    l, r = map(int, input().split())
    change[l - 1] += 1
    change[r] -= 1
ans = []
k = 0
for i in range(N):
    k += change[i]
    ans.append(T[i] if k % 2 else S[i])
print("".join(ans))
```

計算量：O(N + M)

## 間違えやすいところ

- 本当に入れかえると、`N × M` 回になります。

## 覚えておきたいこと

2回で元にもどる操作は、**回数の偶奇**だけを数える。
