# ABC286 C - Rotate and Palindrome

[問題ページ](https://atcoder.jp/contests/abc286/tasks/abc286_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回す回数を全部試す**

## 問題の要約

文字列 S を回文にします。「左端の文字を右端に移す」のに A 円、「1文字を好きな文字に変える」のに B 円かかります。最小の費用を求めてください。

- N ≤ 5000

## 考え方

文字を変えることと、回すことの順番を変えても、費用は同じです。だから、**先に全部回してから**、文字を変えると考えます。

回す回数は 0〜N−1 回を全部試します。k 回回した後の文字列で、

```
前から j 番目と、後ろから j 番目が違う組の個数
```

を数えれば、変える文字の数が分かります（組ごとに、片方だけを変えればよい）。

計算は `N × N/2` = 1250万回です。numpy でまとめてくらべれば、すぐに終わります。

## 小さい例で確認

入力
```text
5 1 2
rrefa
```

出力
```text
3
```

1回回して refar とし、e か a を変えると 1 + 2 = 3 円です。

## コード

```python
import numpy as np

N, A, B = map(int, input().split())
S = np.frombuffer(input().encode(), dtype=np.uint8)
S = np.concatenate([S, S])
ans = 10**18
for k in range(N):
    front = S[k:k + N // 2]
    back = S[k + N - N // 2:k + N][::-1]
    different = int(np.count_nonzero(front != back))
    ans = min(ans, k * A + different * B)
print(ans)
```

計算量：O(N²)

## 間違えやすいところ

- 組の両方の文字を変える必要はありません。1組につき1回です。

## 覚えておきたいこと

操作の順番を入れかえても同じなら、**先に片方をまとめて行う**と考える。
