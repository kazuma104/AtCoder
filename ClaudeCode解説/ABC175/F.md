# ABC175 F - Making Palindrome

[問題ページ](https://atcoder.jp/contests/abc175/tasks/abc175_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：余った文字列を状態にする**

## 問題の要約

N 種類の文字列があり、使うたびにコストがかかります。好きなだけ使ってつなげ、回文を作るときの最小のコストを求めてください（無理なら −1）。

- N ≤ 50、長さ ≤ 20

## 考え方

### 外側から作る

回文を、**左端と右端から同時に**作っていきます。左に置いた文字列と、右に置いた文字列は、外側から順に同じ文字でなければいけません。

長い方の「まだ相手が決まっていない部分」だけを覚えておけば十分です。

```
状態 = (余った文字列, どちら側が余っているか)
```

余りは、必ずどれかの文字列の前か後ろの部分なので、状態は約 `50 × 20 × 2` = 2000 個です。

### 進め方

- 左が余っているとき → 右に文字列を1つ加え、外側から照らし合わせる
- 右が余っているとき → 左に加える

文字が合わなければ使えません。

### 終わり

余りが**回文**（空も含む）なら、全体が回文になります。

コストの小さい順に調べるので、ダイクストラ法を使います。

## 小さい例で確認

入力
```text
3
ba 3
abc 4
cbaa 5
```

出力
```text
7
```

ba + abc では babc なので違い、abc + ba = abcba が回文で、コスト7です。

## コード

```python
from heapq import heappush, heappop

N = int(input())
words = []
for _ in range(N):
    s, c = input().split()
    words.append((s, int(c)))

best = {}
heap = []


def push(cost, rest, side):
    if cost < best.get((rest, side), float("inf")):
        best[(rest, side)] = cost
        heappush(heap, (cost, rest, side))


for s, c in words:  # 最初の1つは左に置く
    push(c, s, "L")

answer = -1
while heap:
    cost, rest, side = heappop(heap)
    if cost > best[(rest, side)]:
        continue
    if rest == rest[::-1]:
        answer = cost
        break
    for s, c in words:
        n = min(len(rest), len(s))
        if side == "L":  # 右に s を加える
            if rest[:n] == s[::-1][:n]:
                if len(rest) > n:
                    push(cost + c, rest[n:], "L")
                else:
                    push(cost + c, s[:len(s) - n], "R")
        else:  # 左に s を加える
            if rest[::-1][:n] == s[:n]:
                if len(rest) > n:
                    push(cost + c, rest[:len(rest) - n], "R")
                else:
                    push(cost + c, s[n:], "L")
print(answer)
```

計算量：O(N² × 長さ² × log) ほど

## 間違えやすいところ

- 真ん中の余りが回文なら、空でなくても完成です。

## 覚えておきたいこと

両側から作るときは、**余った部分だけ**を状態にする。
