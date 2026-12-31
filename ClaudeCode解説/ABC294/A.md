# ABC294 A - Filter

[問題ページ](https://atcoder.jp/contests/abc294/tasks/abc294_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数だけ残す**

## 問題の要約

列 A から偶数だけを、順番を変えずに出力してください。

## 考え方

条件に合うものだけを集めた、新しいリストを作ります。

## 小さい例で確認

入力
```text
5
1 2 3 5 6
```

出力
```text
2 6
```

2 と 6 です。

## コード

```python
N = int(input())
print(*[a for a in map(int, input().split()) if a % 2 == 0])
```

計算量：O(N)

## 間違えやすいところ

- 並べ替えてはいけません。

## 覚えておきたいこと

選び出すのは `[x for x in 列 if 条件]`。
