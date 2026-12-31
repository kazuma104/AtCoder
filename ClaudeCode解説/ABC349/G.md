# ABC349 G - Palindrome Construction

[問題ページ](https://atcoder.jp/contests/abc349/tasks/abc349_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回文の半径から、等しい場所と違う場所を決める**

## 問題の要約

数列 A が与えられます。S_i を中心とする一番長い回文が、ちょうど左右に A_i 個ずつとなるような、正の整数の列 S のうち、辞書順で最小のものを求めてください（なければ No）。

- N ≤ 2×10^5

## 考え方

### 等しい場所

i を中心に左右 A_i 個が回文なので、`S_{i−d} = S_{i+d}`（d ≤ A_i）です。全部書くと多すぎますが、**マナカ法**と同じように、「今までで一番右まで届いた回文」を使うと、新しく必要な条件は N 個以下になります。

右に届いている範囲を r とします。中心 i を左から順に見て、i + A_i が r より大きいときだけ、`r+1 〜 i+A_i` の文字を、反対側の文字と同じにします。それより左の文字の関係は、もう決まっています（矛盾があれば、最後の確認で分かる）。

### 違う場所

回文がそこで止まるので、`S_{i−A_i−1} ≠ S_{i+A_i+1}` です（両方が範囲の中にあるとき）。これは N 個以下です。

### 辞書順で最小

左から順に、文字を決めます。

- 「等しい」相手が左にあるなら、同じ文字にする
- 新しい文字のグループなら、「違う」条件のある相手のうち、もう決まっている文字を集め、それに含まれない**一番小さい正の整数**にする

「違う」条件は、グループ同士の条件にまとめておきます。グループの文字は、一番左の場所で決まります。

### 確認

最後に、できた S について、マナカ法で実際の回文の長さを計算し、A と同じかを確かめます。違えば No です。

「等しい」条件と「違う」条件は、どちらも必要な条件です。最小の S を作っても A と合わないなら、条件に合う S はありません。

## 小さい例で確認

入力
```text
7
0 0 2 0 2 0 0
```

出力
```text
Yes
1 1 2 1 1 1 2
```

3番目を中心に 1 1 2 1 1、5番目を中心に 2 1 1 1 2 という回文があります。

## コード

```python
import sys


def manacher(S):
    N = len(S)
    R = [0] * N
    c = r = 0  # 一番右まで届いた回文の中心と、右端
    for i in range(N):
        k = min(R[2 * c - i], r - i) if i < r else 0
        while i - k - 1 >= 0 and i + k + 1 < N and S[i - k - 1] == S[i + k + 1]:
            k += 1
        R[i] = k
        if i + k > r:
            c, r = i, i + k
    return R


def main():
    N = int(sys.stdin.readline())
    A = list(map(int, sys.stdin.readline().split()))
    group = list(range(N))  # 同じ文字になる、一番左の場所
    r = 0
    for i in range(N):
        while r < i + A[i]:
            r += 1
            group[r] = group[2 * i - r]
        r = max(r, i)
    different = [[] for _ in range(N)]
    for i in range(N):
        a, b = i - A[i] - 1, i + A[i] + 1
        if a >= 0 and b < N:
            a, b = group[a], group[b]
            if a == b:
                print("No")
                return
            different[max(a, b)].append(min(a, b))
    S = [0] * N
    for i in range(N):
        if group[i] < i:
            S[i] = S[group[i]]
            continue
        used = {S[j] for j in different[i]}
        x = 1
        while x in used:
            x += 1
        S[i] = x
    if manacher(S) == A:
        print("Yes")
        print(*S)
    else:
        print("No")


main()
```

計算量：O(N)

## 間違えやすいところ

- 条件に合うかどうかは、作った後に確かめるのが確実です。

## 覚えておきたいこと

回文の長さから元の列を作る問題は、**マナカ法と同じ順番**で「等しい場所」を決める。
