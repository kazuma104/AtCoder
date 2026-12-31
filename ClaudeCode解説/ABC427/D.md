# ABC427 D - The Simple Game

[問題ページ](https://atcoder.jp/contests/abc427/tasks/abc427_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後から逆に、勝ち負けを決める**

## 問題の要約

有向グラフの頂点 1 に駒があり、Alice と Bob が交互に K 回ずつ、矢印に沿って動かします。最後の頂点の文字が A なら Alice、B なら Bob の勝ちです。どちらが勝ちますか（N, M の合計は 2×10^5 以下）。

- K ≤ 10

## 考え方

**最後から逆に**考えます。`win[v]` = 今 v に駒があって、残り t 回動かすとき、Alice が勝てるか、とします。

- t = 0：文字が A なら勝ち
- Bob の番（残りが奇数回）：行ける先の**全部**が Alice の勝ちのときだけ、Alice の勝ち
- Alice の番（残りが偶数回）：行ける先の**どれか1つ**でも Alice の勝ちなら、Alice の勝ち

全部で 2K = 20 回、全部の辺を見ればよいです。

## 小さい例で確認

入力
```text
1
4 6 2
BBAB
1 2
1 3
2 3
3 4
4 1
4 2
```

出力
```text
Alice
```

最後の Bob の番で、頂点 2 と 3 からは A へ、4 からは B（頂点 1, 2）へしか行けません。Alice が 2 か 3 で Bob に渡せるかを、逆にたどって調べます。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    p = 1
    for _ in range(int(data[0])):
        N, M, K = int(data[p]), int(data[p + 1]), int(data[p + 2])
        win = [c == 65 for c in data[p + 3]]
        go = [[] for _ in range(N)]
        for i in range(p + 4, p + 4 + 2 * M, 2):
            go[int(data[i]) - 1].append(int(data[i + 1]) - 1)
        p += 4 + 2 * M
        for _ in range(K):
            win = [all([win[u] for u in g]) for g in go]  # Bob の番
            win = [any([win[u] for u in g]) for g in go]  # Alice の番
        print("Alice" if win[0] else "Bob")


main()
```

計算量：O(K (N + M))

## 間違えやすいところ

- 最後に動かすのは Bob です。逆から見るときは、Bob の番から始めます。

## 覚えておきたいこと

2人のゲームは、**最後から逆に**「全部」と「どれか」で勝ち負けを決める。
