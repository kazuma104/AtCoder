# ABC387 D - Snaky Walk

[問題ページ](https://atcoder.jp/contests/abc387/tasks/abc387_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「次は縦か横か」も状態に入れる**

## 問題の要約

H×W のマスで、S から G へ、縦の移動と横の移動を**交互に**行って進みます。最小の移動回数を求めてください（できなければ −1）。

- H, W ≤ 1000

## 考え方

同じマスにいても、「次に縦に動くか、横に動くか」で、行ける所が違います。だから、`(マス, 次の向き)` を1つの頂点と考えます。頂点は 200万個です。

S からの最初の移動は、縦でも横でもよいので、両方を出発点にして、**幅優先探索**をします。

どちらの向きで G に着いてもかまいません。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 5
.S#.G
.....
.#...
```

出力
```text
7
```

公式の例と同じです。

## コード

```python
def main():
    H, W = map(int, input().split())
    w = W + 2
    S = "#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w
    start, goal = S.index("S"), S.index("G")
    # 0 なら次は縦、1 なら次は横
    free = [[c != "#" for c in S] for _ in range(2)]
    free[0][start] = free[1][start] = False
    now = [[start], [start]]
    steps = 0
    while now[0] or now[1]:
        steps += 1
        after = [[], []]
        for way, d in ((0, w), (1, 1)):
            can = free[1 - way]
            out = after[1 - way]
            for v in now[way]:
                for u in (v - d, v + d):
                    if can[u]:
                        can[u] = False
                        out.append(u)
        if not (free[0][goal] and free[1][goal]):
            print(steps)
            return
        now = after
    print(-1)


main()
```

計算量：O(HW)

## 間違えやすいところ

- マスだけで「訪れた」と記録すると、別の向きで来る道を見落とします。

## 覚えておきたいこと

動き方に決まりがあるときは、**決まりに必要な情報を、頂点に付け足す**。
