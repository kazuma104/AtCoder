# ABC018 D - バレンタインデー

[問題ページ](https://atcoder.jp/contests/abc018/tasks/abc018_4) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全探索 + 貪欲法**

## 問題の要約

女子 N 人から P 人、男子 M 人から Q 人を選びます。女子 x と男子 y の両方が選ばれると、チョコの幸福度 z が得られます。合計の最大値を求めてください。

- N, M ≤ 18

## 考え方

### 両方を全探索すると多すぎる

18人から9人を選ぶ方法は 48620通り。女子と男子の両方で試すと約24億通りになり、間に合いません。

### 女子を決めれば、男子は自動で決まる

女子の P 人を決めると、男子1人ずつについて「この人を選んだときに得られる幸福度」が計算できます。男子同士は影響し合いません。

だから、男子は**幸福度の大きい方から Q 人**を選ぶのが最適です。

全探索するのは女子だけなので、48620通り × 簡単な計算で済みます。

## 小さい例で確認

入力
```text
3 3 1 2 4
1 1 5
1 2 3
2 1 1
2 3 9
```

出力
```text
10
```

女子2を選ぶと、男子1が 1、男子3が 9 で合計10です。女子1なら 5 + 3 = 8 です。

## コード

```python
from itertools import combinations

N, M, P, Q, R = map(int, input().split())
happy = [[0] * M for _ in range(N)]  # happy[女子][男子]
for _ in range(R):
    x, y, z = map(int, input().split())
    happy[x - 1][y - 1] = z

best = 0
for girls in combinations(range(N), P):
    # 男子ごとの、得られる幸福度の合計
    boys = [sum(col) for col in zip(*(happy[g] for g in girls))]
    boys.sort(reverse=True)
    best = max(best, sum(boys[:Q]))
print(best)
```

計算量：O(C(N,P) × (PM + M log M))

## 間違えやすいところ

- 「幸福度の大きいチョコから順に選ぶ」では正しくありません。人数の制限があり、1人が複数のチョコに関わるからです。

## 覚えておきたいこと

2つのものを選ぶとき、**片方だけ全探索し、もう片方は貪欲**に決める。
