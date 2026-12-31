# ABC425 B - Find Permutation 2

[問題ページ](https://atcoder.jp/contests/abc425/tasks/abc425_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りの数で埋める**

## 問題の要約

長さ N の列 A には、−1 か 1〜N の数が入っています。−1 をうまく変えて、1〜N の並べ替えにできるなら `Yes` とその列を、できないなら `No` を出力してください。

## 考え方

できないのは、−1 以外に同じ数が 2 回以上あるときだけです。それ以外は、まだ使っていない数を、−1 の場所に順に入れればよいです。

## 小さい例で確認

入力
```text
4
-1 -1 2 -1
```

出力
```text
Yes
1 3 2 4
```

残りの 1, 3, 4 を入れます。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
B = [a for a in A if a != -1]
if len(set(B)) < len(B):
    print("No")
else:
    rest = [x for x in range(1, N + 1) if x not in B]
    print("Yes")
    print(*[a if a != -1 else rest.pop(0) for a in A])
```

計算量：O(N²)

## 間違えやすいところ

- 答えは何通りもあるので、例と違っていてもかまいません。

## 覚えておきたいこと

埋める問題は、**使っていないものを集めて順に入れる**。
