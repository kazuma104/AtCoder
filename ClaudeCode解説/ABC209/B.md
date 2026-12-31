# ABC209 B - Can you buy them all?

[問題ページ](https://atcoder.jp/contests/abc209/tasks/abc209_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数番目の個数だけ引く**

## 問題の要約

N 個の商品の値段があり、偶数番目は 1 円引きです。X 円で全部買えるなら `Yes`、買えないなら `No` を出力してください。

## 考え方

偶数番目は `N // 2` 個あるので、割引の合計は `N // 2` 円です。`合計 − N // 2` を X とくらべます。

## 小さい例で確認

入力
```text
2 3
1 3
```

出力
```text
Yes
```

1 + 2 = 3 円です。

## コード

```python
N, X = map(int, input().split())
print("Yes" if sum(map(int, input().split())) - N // 2 <= X else "No")
```

計算量：O(N)

## 間違えやすいところ

- 奇数番目は割引されません。

## 覚えておきたいこと

1〜N の偶数の個数は `N // 2`。
