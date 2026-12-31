# ABC415 A - Unsupported Type

[問題ページ](https://atcoder.jp/contests/abc415/tasks/abc415_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：含まれるか**

## 問題の要約

列 A に X が含まれるなら `Yes`、含まれないなら `No` を出力してください。

## 考え方

`in` で調べます。

## 小さい例で確認

入力
```text
5
3 1 4 1 5
4
```

出力
```text
Yes
```

3 番目にあります。

## コード

```python
N = int(input())
A = input().split()
print("Yes" if input() in A else "No")
```

計算量：O(N)

## 間違えやすいところ

- 両方とも文字列のまま、または両方とも整数にしてくらべます。

## 覚えておきたいこと

含まれるかは `in`。
