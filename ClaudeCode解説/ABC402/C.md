# ABC402 C - Dislike Foods

[問題ページ](https://atcoder.jp/contests/abc402/tasks/abc402_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：食材から料理へ、残りの数を減らす**

## 問題の要約

N 種類の食材が全部苦手です。料理 i には食材 K_i 種類が使われ、苦手な食材が1つでもあると食べられません。1日に1つずつ苦手な食材をなくすとき、毎日、食べられる料理の数を答えてください。

- N, M, K の合計 ≤ 3×10^5

## 考え方

毎日、全部の料理を調べ直すと時間がかかります。

料理ごとに、「**苦手な食材の残りの数**」を持ちます。食材 b が苦手でなくなったら、b を使う料理の残りを1ずつ減らします。残りが 0 になった料理は、食べられるようになります。

「食材 → 使っている料理のリスト」を先に作っておけば、減らす回数は、全部で K の合計回です。

## 小さい例で確認

入力
```text
3 2
2 1 2
2 2 3
2 1 3
```

出力
```text
0
1
2
```

1日目は 2、2日目に 1 がなくなって、料理 1 が食べられます。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
dishes = [[] for _ in range(N + 1)]  # 食材 -> 使っている料理
rest = []
for i in range(M):
    K, *A = map(int, input().split())
    rest.append(K)
    for a in A:
        dishes[a].append(i)
ans = 0
for b in map(int, input().split()):
    for i in dishes[b]:
        rest[i] -= 1
        if rest[i] == 0:
            ans += 1
    print(ans)
```

計算量：O(N + M + K の合計)

## 間違えやすいところ

- 入力の各行は、最初の数が K_i です。

## 覚えておきたいこと

「全部そろったら」の条件は、**残りの数を減らして 0 になるのを待つ**。
