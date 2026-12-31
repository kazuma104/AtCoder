# ABC386 D - Diagonal Separation

[問題ページ](https://atcoder.jp/contests/abc386/tasks/abc386_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：白の右下に黒があったらだめ**

## 問題の要約

N×N のマスを、「どの行も、左から何個かが黒で残りが白」「どの列も、上から何個かが黒で残りが白」になるように塗ります。M 個のマスの色が決まっているとき、塗れますか。

- N ≤ 10^9、M ≤ 2×10^5

## 考え方

黒のマス (x, y) があると、その行の左側と、その列の上側が全部黒になります。それを続けると、**左上の長方形の全部**が黒になります。

だから、だめなのは、「白のマス (a, b) の右下（`x ≥ a` かつ `y ≥ b`）に、黒のマス (x, y) がある」ときです。それがなければ、黒のマスの左上を全部黒に塗れば、条件を満たします。

行の番号の**大きい順**に見ていき、「今までの黒の列番号の最大」を持ちます。白のマス (a, b) が来たときに、`b ≤ 最大` なら `No` です。

同じ行の中では、黒を先に処理します。

## 小さい例で確認

入力
```text
4 3
4 1 B
3 2 W
1 3 B
```

出力
```text
Yes
```

白 (3, 2) の右下に、黒はありません。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
cells = []
for _ in range(M):
    x, y, c = input().split()
    cells.append((-int(x), c, int(y)))  # 行の大きい順。同じ行では B が W より先
cells.sort()
right = 0  # 今までの黒の、列番号の最大
ans = "Yes"
for x, c, y in cells:
    if c == "B":
        right = max(right, y)
    elif y <= right:
        ans = "No"
        break
print(ans)
```

計算量：O(M log M)

## 間違えやすいところ

- 同じ行に黒と白があるときも調べるために、黒を先に見ます。

## 覚えておきたいこと

「左上へ広がる」条件は、**片方で並べ替えて、もう片方の最大**を持つ。
