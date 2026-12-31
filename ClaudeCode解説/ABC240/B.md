# ABC240 B - Count Distinct Integers

[問題ページ](https://atcoder.jp/contests/abc240/tasks/abc240_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：種類の数**

## 問題の要約

長さ N の列に、何種類の整数があるか求めてください。

## 考え方

集合に入れて個数を数えます。

## 小さい例で確認

入力
```text
6
1 4 1 2 2 1
```

出力
```text
3
```

1, 2, 4 です。

## コード

```python
N = int(input())
print(len(set(input().split())))
```

計算量：O(N)

## 間違えやすいところ

- 並べ替えなくても数えられます。

## 覚えておきたいこと

種類の数は `len(set(…))`。
