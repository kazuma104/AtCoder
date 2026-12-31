# ABC116 D - Various Sushi

[問題ページ](https://atcoder.jp/contests/abc116/tasks/abc116_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：貪欲法 + 入れ替え**

## 問題の要約

N 個の寿司（種類とおいしさ）から K 個選びます。点数は「おいしさの合計 + 種類の数の2乗」です。最大値を求めてください。

- N ≤ 10^5

## 考え方

### まず、おいしい順に K 個

種類を気にせず、おいしい順に K 個選びます。これがおいしさの合計の最大です。

### 種類を1つずつ増やす

種類を増やすには、

- **入れる**：まだ選んでいない種類の中で、一番おいしいもの（おいしい順に見て、初めて出てくる種類）
- **外す**：同じ種類が2個以上ある中で、一番おいしくないもの

を入れ替えます。種類が1つずつ増えるので、そのたびに点数を計算して最大を取ります。

外せる寿司は、最初の K 個を選ぶときに「すでに選んだ種類」のものをリストに入れておきます。おいしい順に入るので、**最後のものが一番おいしくない**寿司です。後ろから取り出せばよいので、並べ替えは不要です。

## 小さい例で確認

入力
```text
4 2
1 9
1 8
2 6
3 1
```

出力
```text
19
```

最初は 9+8 で、1種類なので 17+1 = 18。8 を 6 に替えると、15 + 2² = 19 です。

## コード

```python
import sys
input = sys.stdin.readline

N, K = map(int, input().split())
sushi = sorted((tuple(map(int, input().split())) for _ in range(N)), key=lambda s: -s[1])

used = set()  # 選んだ種類
extra = []  # 外してもよい寿司（同じ種類の2個目以降）
total = 0
for t, d in sushi[:K]:
    total += d
    if t in used:
        extra.append(d)
    else:
        used.add(t)

best = total + len(used) ** 2
for t, d in sushi[K:]:
    if not extra:
        break
    if t not in used:  # 新しい種類を入れて、1つ外す
        used.add(t)
        total += d - extra.pop()
        best = max(best, total + len(used) ** 2)
print(best)
```

計算量：O(N log N)

## 間違えやすいところ

- 種類を増やすと点数が一度下がり、その後で上がることがあります。途中でやめず、全部調べます。

## 覚えておきたいこと

2つの良さがあるときは、**片方の最大から始めて、少しずつもう片方へ**移す。
