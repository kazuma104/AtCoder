# ABC324 A - Same

[問題ページ](https://atcoder.jp/contests/abc324/tasks/abc324_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部同じか**

## 問題の要約

N 個の整数が全部同じなら `Yes`、違えば `No` を出力してください。

## 考え方

集合に入れて、種類が 1 つかを調べます。

## 小さい例で確認

入力
```text
3
3 2 4
```

出力
```text
No
```

3 種類あります。

## コード

```python
N = int(input())
print("Yes" if len(set(input().split())) == 1 else "No")
```

計算量：O(N)

## 間違えやすいところ

- となりだけでなく、全部を調べます。

## 覚えておきたいこと

全部同じ ＝ 種類が 1 つ。
