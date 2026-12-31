# ABC352 F - Estimate Order

[問題ページ](https://atcoder.jp/contests/abc352/tasks/abc352_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：差が分かっている人を、かたまりのまま動かす**

## 問題の要約

N 人の順位について、「A_i の順位 − B_i の順位 = C_i」という情報が M 個あります。順位が1つに決まる人はその順位を、決まらない人は −1 を答えてください。

- N ≤ 16

## 考え方

### かたまりにする

情報でつながった人同士は、順位の差が全部決まっています。だから、グループごとに「形」が決まっていて、全体をずらすことだけができます。

グループの形を、「使う順位の集合」の**ビット**で表します。一番小さい人を 1 位に置いた形 `mask` を、s だけずらすと `mask << s` です。

### 全部のグループをすき間なく置く

グループ g を s だけずらして置けるかどうかは、残りのグループで、残りの順位をぴったり埋められるかで決まります。

- `front[g]` = グループ 0 〜 g−1 を置いたときに使う順位の集合として、できるもの全部
- `back[g]` = グループ g+1 以降を置いたときの、できるもの全部

を先に作っておきます。すると、「front の中の集合 S で、`mask << s` と重ならず、残りの順位の集合が back に入っている」ものがあるかを調べればよいです。

ずらし方が1通りだけなら、そのグループの全員の順位が決まります。

## 小さい例で確認

入力
```text
5 2
2 3 3
5 4 3
```

出力
```text
3 -1 -1 -1 -1
```

差 3 の組が2つなので、(1, 4) と (2, 5) を使い、残りの人1は 3 位です。

## コード

```python
def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        a, b, c = map(int, input().split())
        graph[a - 1].append((b - 1, -c))
        graph[b - 1].append((a - 1, c))
    place = [None] * N  # グループの中での位置
    groups = []  # (人の一覧, 形)
    for s in range(N):
        if place[s] is not None:
            continue
        place[s] = 0
        people = [s]
        for v in people:
            for u, d in graph[v]:
                if place[u] is None:
                    place[u] = place[v] + d
                    people.append(u)
        low = min(place[v] for v in people)
        mask = 0
        for v in people:
            place[v] -= low
            mask |= 1 << place[v]
        groups.append((people, mask))
    full = (1 << N) - 1

    def extend(sets, mask):  # 今までの集合に、このグループを加える
        shifts = [mask << s for s in range(N) if mask << s <= full]
        return {S | m for S in sets for m in shifts if not S & m}

    front = [{0}]
    for _, mask in groups:
        front.append(extend(front[-1], mask))
    back = {0}
    ans = [-1] * N
    for g in range(len(groups) - 1, -1, -1):
        people, mask = groups[g]
        possible = []
        for s in range(N):
            m = mask << s
            if m <= full and any(not S & m and full ^ S ^ m in back for S in front[g]):
                possible.append(s)
        if len(possible) == 1:
            for v in people:
                ans[v] = place[v] + possible[0] + 1
        back = extend(back, mask)
    print(*ans)


main()
```

計算量：O(2^N × N)

## 間違えやすいところ

- 「残りのグループをぴったり置けるか」まで確かめる必要があります。自分のグループだけ見ても決まりません。

## 覚えておきたいこと

「かたまりのまま置く」問題は、**形をビットにしてずらし、前と後ろの集合を合わせる**。
