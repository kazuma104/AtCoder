# ABC276 E - Round Trip

[問題ページ](https://atcoder.jp/contests/abc276/tasks/abc276_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：始点の隣同士がつながっているか**

## 問題の要約

迷路の始点 S から出発して、同じマスを2回通らずに S にもどる、長さ4以上の道があるか判定してください。

- H × W ≤ 10^6

## 考え方

S から出て S にもどる道は、S の隣のマス a へ出て、別の隣のマス b から S にもどります。a から b へは、**S を通らずに**行かなければなりません。

だから、「S を障害物だと思ったとき、S の隣の（最大4つの）マスの中に、つながっている2つがあるか」を調べればよいです。

隣のマスから順に、まだ印のない所へ探索（DFS か BFS）をします。探索を始めようとした隣のマスに、もう印が付いていたら、前の隣のマスとつながっているので Yes です。

道があれば、同じマスを通らない道も必ずあります（むだな寄り道を省けばよい）。

## 小さい例で確認

入力
```text
3 3
S..
.#.
...
```

出力
```text
Yes
```

真ん中の障害物の周りを1周できます。

## コード

```python
def main():
    H, W = map(int, input().split())
    # 周りを障害物で囲んで、1 列に並べる
    grid = "#" * (W + 2)
    for _ in range(H):
        grid += "#" + input() + "#"
    grid += "#" * (W + 2)
    s = grid.index("S")
    free = [c == "." for c in grid]
    moves = (1, -1, W + 2, -W - 2)
    for d in moves:
        start = s + d
        if grid[start] != ".":
            continue
        if not free[start]:  # 前の隣のマスから来られた
            print("Yes")
            return
        free[start] = False
        stack = [start]
        while stack:
            v = stack.pop()
            for e in moves:
                if free[v + e]:
                    free[v + e] = False
                    stack.append(v + e)
    print("No")


main()
```

計算量：O(HW)

## 間違えやすいところ

- すぐに S へもどる道は長さ2なので、数えません。

## 覚えておきたいこと

「出発点にもどる輪」は、**出発点を取り除いて、隣同士がつながっているか**を調べる。
