# ABC293 C - Make Takahashi Happy

[問題ページ](https://atcoder.jp/contests/abc293/tasks/abc293_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：道を全部試す**

## 問題の要約

H×W のマスに数が書かれています。左上から右下まで、右か下に進む道のうち、通った数が全部違うものは何通りですか。

- H, W ≤ 10

## 考え方

道の数は、多くても `C(18, 9)` = 48620 通りなので、全部試せます。

再帰で、「今の場所」と「今までに通った数の集合」を持って進みます。次のマスの数が、もう集合にあれば、そこには進みません。

右下に着いたら1通りと数えます。もどるときは、集合からその数を消します。

## 小さい例で確認

入力
```text
2 3
1 2 3
4 2 5
```

出力
```text
2
```

1→2→3→5 と 1→4→2→5 です。

## コード

```python
H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]


def search(i, j, seen):
    if i == H or j == W or A[i][j] in seen:
        return 0
    if i == H - 1 and j == W - 1:
        return 1
    seen.add(A[i][j])
    count = search(i + 1, j, seen) + search(i, j + 1, seen)
    seen.discard(A[i][j])
    return count


print(search(0, 0, set()))
```

計算量：O(C(H+W−2, H−1) × (H+W))

## 間違えやすいところ

- もどるときに集合から消さないと、別の道に影響します。

## 覚えておきたいこと

道の数が少なければ、**深さ優先探索で全部試す**。
