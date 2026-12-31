# ABC273 Ex - Inv(0,1)ving Insert(1,0)n

[問題ページ](https://atcoder.jp/contests/abc273/tasks/abc273_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：分数の木の道を、最後に通った時刻で塗る**

## 問題の要約

列 ((0,1), (1,0)) から始めて、隣同士 (a,b), (c,d) の間に (a+c, b+d) を入れることができます。整数の組の列 S の全部の連続した部分について、「全部の組を作るための最小の操作回数（無理なら 0）」の合計を求めてください（998244353 で割った余り）。

- N ≤ 10^5、数 ≤ 10^9

## 考え方

### 分数の木

この操作でできる組は、**シュターン・ブロコット木**という木になります。根は (1,1) で、(a,b) を作るには、**根から (a,b) までの頂点を全部**作らなければなりません。a と b の最大公約数が 1 でない組は作れません。

だから、f(T) は「T のそれぞれの組への、根からの道を全部合わせた頂点の数」です。(0,1) と (1,0) は最初からあるので 0 です。

### 右端を1つずつ動かす

右端を r に決めて、左端 l を全部足します。頂点 v が数えられるのは、「v を最後に通った番号」が l 以上のときです。だから、合計は `Σ_v (最後に通った番号 − 区切り)` です（区切り = 作れない組が最後に出た番号）。

r を1つ進めると、根から S_r までの道の頂点が、全部「最後に通ったのは r」になります。

### 道をまとめて塗る

道は長くなりますが、「右に k 回、左に k' 回、…」のように**同じ向きをまとめる**と、ユークリッドの互除法と同じで、曲がる回数は40回くらいまでです。

まっすぐな部分1本ごとに、「先頭から何個目までが、いつ塗られたか」を**スタック**で持ちます。先頭から k 個を r で塗ると、k 個以下の古い区切りは消えます。1回に1つ積み、消すのは積んだ分だけなので、全体で速く終わります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 2
2 1
2 2
```

出力
```text
7
```

[1]: 2回、[2]: 2回、[1,2]: 3回です。(2,2) を含むものは 0 です。

## コード

```python
import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    MOD = 998244353
    ans = 0

    def reset():
        # following[i] = {k: まっすぐな部分 i の k 個目で曲がった先の番号}
        return [{}, {}], [[(0, 0)], [(0, 0)]]

    following, stacks = reset()
    start = 0  # 作れない組が最後に出た番号
    root = 0  # 根を最後に通ったのは何番目か
    total = 0  # Σ (最後に通った番号 - start)
    for r in range(1, N + 1):
        a, b = data[2 * r - 1], data[2 * r]
        if gcd(a, b) != 1:
            following, stacks = reset()
            start = r
            root = 0
            total = 0
            continue
        if a > 0 and b > 0:
            time = r - start
            total += time - root
            root = time
            line = 0 if a > b else 1  # 最初に進む向き
            while a != b:  # (1, 1) になるまで
                if a > b:
                    k = (a - 1) // b
                    a -= k * b
                else:
                    k = (b - 1) // a
                    b -= k * a
                # まっすぐな部分 line の先頭から k 個を、time で塗る
                # スタックには (先頭から何個目まで, 時刻)。上ほど先頭に近い
                stack = stacks[line]
                done = 0
                while len(stack) > 1 and stack[-1][0] <= k:
                    end, old = stack.pop()
                    total += (time - old) * (end - done)
                    done = end
                if done < k:  # 途中まで重なる部分
                    old = stack[-1][1]
                    total += (time - old) * (k - done)
                stack.append((k, time))
                if a != b:
                    branch = following[line]
                    if k not in branch:
                        branch[k] = len(stacks)
                        following.append({})
                        stacks.append([(0, 0)])
                    line = branch[k]
        ans += total
    print(ans % MOD)


main()
```

計算量：O(N log(最大値))

## 間違えやすいところ

- 根 (1,1) も、1回の操作で作る頂点です。
- (0, 1) と (1, 0) は、何もしなくてもあります。

## 覚えておきたいこと

全部の区間の「種類の数」の合計は、**右端を動かして、最後に出た番号を足す**。長い道は、同じ向きをまとめる。
