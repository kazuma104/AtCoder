# ABC304 C - Virus

[問題ページ](https://atcoder.jp/contests/abc304/tasks/abc304_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：近い人へ順に広げる**

## 問題の要約

N 人が平面上にいます。人1が感染し、感染した人から距離 D 以内の人にも感染が広がります。最後に感染しているのは誰か答えてください。

- N ≤ 2000

## 考え方

距離が D 以内の2人を線で結んだグラフで、人1から行ける人を**幅優先探索**で調べます。

感染した人を1人ずつ取り出し、まだ感染していない全員との距離を調べます。`N²` = 400万回で済みます。

距離は、ルートを使わず、`dx² + dy² ≤ D²` で判定します。

## 小さい例で確認

入力
```text
4 5
2 -1
3 1
8 8
0 5
```

出力
```text
Yes
Yes
No
Yes
```

1 → 2 → 4 と広がります。

## コード

```python
def main():
    N, D = map(int, input().split())
    P = [tuple(map(int, input().split())) for _ in range(N)]
    sick = [False] * N
    sick[0] = True
    queue = [0]
    for i in queue:
        x, y = P[i]
        for j in range(N):
            if not sick[j] and (P[j][0] - x) ** 2 + (P[j][1] - y) ** 2 <= D * D:
                sick[j] = True
                queue.append(j)
    for s in sick:
        print("Yes" if s else "No")


main()
```

計算量：O(N²)

## 間違えやすいところ

- 人1から直接近い人だけでなく、間に人をはさんでも広がります。

## 覚えておきたいこと

距離の比較は、**2乗のまま**行うと誤差が出ない。
