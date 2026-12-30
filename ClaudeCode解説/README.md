# Claude Code による解説

AtCoder の問題を Claude Code が解き、考え方から順に説明したものです。
自分で少し考えてから読むのがおすすめです。

| 解説 | 問題名 | 使う考え方 | コード |
|---|---|---|---|
| [ABC171 D](ABC171/D.md) | Replacing | 個数で管理する | [D.py](ABC171/D.py) |
| [ABC172 D](ABC172/D.md) | Sum of Divisors | 足す順番を入れ替える | [D.py](ABC172/D.py) |
| [ABC173 D](ABC173/D.md) | Chat in a Circle | 貪欲法 | [D.py](ABC173/D.py) |
| [ABC174 D](ABC174/D.md) | Alter Altar | 最終形から考える | [D.py](ABC174/D.py) |
| [ABC175 D](ABC175/D.md) | Moving Piece | ループ（周期）を利用する | [D.py](ABC175/D.py) |
| [ABC176 D](ABC176/D.md) | Wizard in Maze | 0-1 BFS | [D.py](ABC176/D.py) |
| [ABC177 D](ABC177/D.md) | Friends | Union-Find | [D.py](ABC177/D.py) |
| [ABC178 D](ABC178/D.md) | Redistribution | DP + 累積和 | [D.py](ABC178/D.py) |
| [ABC179 D](ABC179/D.md) | Leaping Tak | DP + 累積和 | [D.py](ABC179/D.py) |
| [ABC179 E](ABC179/E.md) | Sequence Sum | ループ（周期）を見つける | [E.py](ABC179/E.py) |

## おすすめの読む順番

1. **発想の転換**：ABC171 D → ABC174 D → ABC172 D → ABC173 D
2. **DP と累積和**：ABC178 D → ABC179 D
3. **ループを見つける**：ABC179 E → ABC175 D
4. **グラフ**：ABC177 D → ABC176 D

## 確認したこと

- 問題ページのサンプルがすべて正解になること
- 小さいランダムな入力で、全探索の答えと一致すること（各150ケース）

AtCoder への提出はしていないので、ジャッジの結果（AC）は未確認です。
