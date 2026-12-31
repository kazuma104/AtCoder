# ABC465 C - Reverse Permutation

[問題ページ](https://atcoder.jp/contests/abc465/tasks/abc465_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：反転する代わりに、どちらに付けるかを変える**

## 問題の要約

数列 (1, 2, …, N) に、k = 1〜N の順に、「S_k が o なら、先頭 k 個を反転する」を行います。最後の数列を求めてください。

- N ≤ 5×10^5

## 考え方

k 番目の操作は、「k を後ろに付けて、o なら全体を反転する」ことと同じです（k より後ろの数は、まだ付けていないと考える）。

本当に反転すると遅いので、「今、反転しているか」のしるしだけを持ちます。

- 反転していないとき：k を**後ろ**に付ける
- 反転しているとき：見た目の後ろは、本当の先頭なので、k を**前**に付ける

o なら、しるしを逆にします。最後に、反転しているなら1回だけ本当に反転します。両はしに付けられる `deque` を使います。

## 小さい例で確認

入力
```text
4
oxox
```

出力
```text
3 2 1 4
```

1 → 1,2 → 3,2,1 → 3,2,1,4 です。… 最後の x では反転しません。

## コード

```python
from collections import deque

N = int(input())
S = input()
line = deque()
flipped = False
for k in range(N):
    if flipped:
        line.appendleft(k + 1)
    else:
        line.append(k + 1)
    if S[k] == "o":
        flipped = not flipped
if flipped:
    line.reverse()
print(*line)
```

計算量：O(N)

## 間違えやすいところ

- k を付けてから反転します。順番を逆にしないようにします。

## 覚えておきたいこと

全体の反転は、**しるしを1つ持って、付ける側を変える**。
