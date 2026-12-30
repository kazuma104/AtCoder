# ABC126 E - 1 or 2

[問題ページ](https://atcoder.jp/contests/abc126/tasks/abc126_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Union-Find**

## 問題の要約

1 か 2 が書かれた N 枚のカードがあります。「A_x + A_y + z は偶数」という情報が M 個あります。1枚めくるのにコスト1かかるとき、全部を当てる最小のコストを求めてください。

- N, M ≤ 10^5

## 考え方

情報 (x, y, z) があると、A_x が分かれば A_y も分かります。1 か 2 のどちらかなので、偶奇が分かれば十分だからです。z の値は関係ありません。

だから、情報でつながったカードは、**1枚めくれば全部**分かります。つながっていないグループは、別にめくる必要があります。

答えは**グループの数**です。

## 小さい例で確認

入力
```text
3 1
1 2 1
```

出力
```text
2
```

{1,2} と {3} の2グループです。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
parent = list(range(N + 1))


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


groups = N
for _ in range(M):
    x, y, z = map(int, input().split())
    x, y = find(x), find(y)
    if x != y:
        parent[x] = y
        groups -= 1
print(groups)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- z を使って値を計算する必要はありません。

## 覚えておきたいこと

「1つ分かれば芋づる式に分かる」は、**グループの数**を数える。
