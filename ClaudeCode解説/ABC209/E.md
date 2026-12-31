# ABC209 E - Shiritori

[問題ページ](https://atcoder.jp/contests/abc209/tasks/abc209_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：負けから逆にたどる**

## 問題の要約

前の単語の最後の3文字で始まる単語を言う「3しりとり」を、2人で行います。言えなくなった方が負けです。それぞれの単語から始めたとき、勝敗を答えてください（永遠に続くなら Draw）。

- N ≤ 2×10^5

## 考え方

### グラフにする

**3文字の並び**を頂点、単語を「最初の3文字 → 最後の3文字」の辺とします。「今、この3文字から始まる単語を言う番」の人の勝敗を考えます。

- 辺がない頂点 → 言えないので**負け**
- 行き先に「負け」が1つでもある → **勝ち**
- 行き先が全部「勝ち」 → **負け**

### 逆にたどる

輪があるので、普通の順番では計算できません。そこで、**決まった頂点から逆向きに**たどります。

- 負けの頂点に入ってくる辺の元は、勝ち
- 勝ちの頂点に入ってくる辺の元は、「残りの行き先の数」を1減らす。0 になったら負け

最後まで決まらなかった頂点は、どちらも負けないように動けるので、引き分けです。

単語 s を言った後は、**相手**が「s の最後の3文字」の番になります。相手が負けなら高橋の勝ちです。

## 小さい例で確認

入力
```text
2
abcd
bcdefg
```

出力
```text
Aoki
Takahashi
```

abcd の後、青木は bcdefg を言え、次に efg で始まる単語がないので青木の勝ちです。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
number = {}


def index(s):
    if s not in number:
        number[s] = len(number)
    return number[s]


ends = []
edges = []
for _ in range(N):
    s = input().strip()
    a, b = index(s[:3]), index(s[-3:])
    edges.append((a, b))
    ends.append(b)

SIZE = len(number)
back = [[] for _ in range(SIZE)]  # 逆向きの辺
left = [0] * SIZE  # まだ決まっていない行き先の数
for a, b in edges:
    back[b].append(a)
    left[a] += 1

LOSE, WIN = 1, 2
result = [0] * SIZE
queue = [v for v in range(SIZE) if left[v] == 0]
for v in queue:
    result[v] = LOSE
for v in queue:
    for u in back[v]:
        if result[u]:
            continue
        if result[v] == LOSE:
            result[u] = WIN
            queue.append(u)
        else:
            left[u] -= 1
            if left[u] == 0:
                result[u] = LOSE
                queue.append(u)

names = {0: "Draw", LOSE: "Takahashi", WIN: "Aoki"}
for b in ends:
    print(names[result[b]])
```

計算量：O(N)

## 間違えやすいところ

- 高橋が単語を言った後は、青木の番です。勝ち負けが逆になります。

## 覚えておきたいこと

輪のあるゲームは、**負けが決まった所から逆に**たどる（後退解析）。
