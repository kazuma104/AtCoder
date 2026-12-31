# ABC289 C - Coverage

[問題ページ](https://atcoder.jp/contests/abc289/tasks/abc289_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：集合の選び方を全部試す**

## 問題の要約

1〜N の数でできた集合が M 個あります。そこから1個以上選んで、1〜N の全部の数が、選んだ集合のどれかに入っているようにする選び方は何通りですか。

- N, M ≤ 10

## 考え方

選び方は `2^10` = 1024 通りしかないので、全部試せます（**ビット全探索**）。

選んだ集合を全部合わせて、1〜N の N 種類がそろっているかを調べます。

集合も「数 x があれば x 番目のビットを 1」とした整数で表すと、合わせる計算は OR だけで済みます。

## 小さい例で確認

入力
```text
3 3
2
1 2
2
1 3
1
2
```

出力
```text
3
```

{1,2}+{1,3}、{1,3}+{2}、全部、の3通りです。

## コード

```python
N, M = map(int, input().split())
sets = []
for _ in range(M):
    input()
    sets.append(sum(1 << (int(a) - 1) for a in input().split()))
ans = 0
for choice in range(1 << M):
    union = 0
    for i in range(M):
        if choice >> i & 1:
            union |= sets[i]
    if union == (1 << N) - 1:
        ans += 1
print(ans)
```

計算量：O(2^M × M)

## 間違えやすいところ

- 何も選ばないときは N ≥ 1 なので条件を満たさず、数えられません。

## 覚えておきたいこと

個数が 10〜20 なら、**2^M 通りを全部試す**。
