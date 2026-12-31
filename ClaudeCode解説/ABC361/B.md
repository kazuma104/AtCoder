# ABC361 B - Intersection of Cuboids

[問題ページ](https://atcoder.jp/contests/abc361/tasks/abc361_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの方向の重なり**

## 問題の要約

辺が軸に平行な直方体が 2 つあります。重なった部分の体積が 0 より大きければ `Yes`、違えば `No` を出力してください。

## 考え方

直方体が重なるのは、x, y, z の **3 つの方向で全部、範囲が重なる**ときです。

1 つの方向では、`max(始まり) < min(終わり)` なら重なります。

## 小さい例で確認

入力
```text
0 0 0 4 5 6
2 3 4 5 6 7
```

出力
```text
Yes
```

x は 2〜4、y は 3〜5、z は 4〜6 で重なります。

## コード

```python
A = list(map(int, input().split()))
B = list(map(int, input().split()))
print("Yes" if all(max(A[i], B[i]) < min(A[i + 3], B[i + 3]) for i in range(3)) else "No")
```

計算量：O(1)

## 間違えやすいところ

- 面がくっついているだけでは、体積は 0 です。`<` にします。

## 覚えておきたいこと

箱の重なりは、**方向ごとに分けて**考える。
