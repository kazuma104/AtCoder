# ABC479 D - Back and Forth Distance

[問題ページ](https://atcoder.jp/contests/abc479/tasks/abc479_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直接行くか、反対側へ1回寄り道するか**

## 問題の要約

N 個のマスが並んでいます。マス i からは、左のどのマスへもコスト L_i、右のどのマスへもコスト R_i で動けます。Q 個の質問 (s, t) ごとに、最小のコストを答えてください。

- N, Q ≤ 3×10^5

## 考え方

s < t（右へ行きたい）とします。

- 直接行く：`R_s`
- s から右へ行くなら、どこへ行ってもコストは同じ R_s なので、直接 t へ行くのが一番よい
- 先に左へ行く（コスト L_s）：左のどのマス j へも行ける。そこから右へ、R_j で t へ直接行ける。だから、**左側で一番小さい R** を使う

```
答え = min( R_s, L_s + min_{j < s} R_j )
```

左へ2回以上行っても、1回で行けるので、むだです。

s > t のときは、左右を逆にした同じ式です。「左側の R の最小」「右側の L の最小」を、先に計算しておきます。

## 小さい例で確認

入力
```text
3 2
5 1
9 1
2 3
2 1
```

出力
```text
1
2
```

2 → 1 は、直接なら 5、3 へ寄れば 1 + 1 = 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    INF = 1 << 60
    L = [INF, INF] + data[2:1 + N]
    R = [INF] + data[1 + N:2 * N] + [INF]
    left = [INF] * (N + 2)  # 自分より左の R の最小
    for i in range(2, N + 1):
        left[i] = min(left[i - 1], R[i - 1])
    right = [INF] * (N + 2)  # 自分より右の L の最小
    for i in range(N - 1, 0, -1):
        right[i] = min(right[i + 1], L[i + 1])
    out = []
    for i in range(2 * N, 2 * N + 2 * Q, 2):
        s, t = data[i], data[i + 1]
        if s < t:
            out.append(min(R[s], L[s] + left[s]))
        else:
            out.append(min(L[s], R[s] + right[s]))
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 答えは、t の場所によりません（s より右か左かだけ）。

## 覚えておきたいこと

「どこへでも同じコスト」の移動は、**寄り道は1回で十分**。最小を先に求めておく。
