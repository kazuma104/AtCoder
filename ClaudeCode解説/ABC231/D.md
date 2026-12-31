# ABC231 D - Neighbors

[問題ページ](https://atcoder.jp/contests/abc231/tasks/abc231_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣は2人まで、輪はだめ**

## 問題の要約

N 人を横一列に並べます。「A_i と B_i は隣り合う」という M 個の条件を全部満たせるか判定してください。

- N, M ≤ 10^5

## 考え方

人を頂点、条件を辺としたグラフを考えます。一列に並べられるのは、グラフが何本かの**まっすぐな線**になっているときです。

- 1人の隣は最大2人 → どの頂点も、つながる辺は **2 本以下**
- 一列なので、ぐるっと1周する**輪があってはいけない**

輪は Union-Find で調べます。辺を加えるとき、2人がすでに同じグループなら輪ができます。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
Yes
```

1, 2, 3 と並べます。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


degree = [0] * (N + 1)
ok = True
for _ in range(M):
    a, b = map(int, input().split())
    degree[a] += 1
    degree[b] += 1
    a, b = find(a), find(b)
    if a == b:  # 輪ができる
        ok = False
    parent[a] = b
print("Yes" if ok and max(degree) <= 2 else "No")
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 辺の数だけでなく、輪があるかも調べます（3人が全員隣り合う、は無理）。

## 覚えておきたいこと

「一列に並べる」条件は、**辺が2本以下 + 輪がない**。
