# ABC252 B - Takahashi's Failure

[問題ページ](https://atcoder.jp/contests/abc252/tasks/abc252_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最大のものに嫌いなものがあるか**

## 問題の要約

N 個の食品のおいしさ A_i と、嫌いな食品の番号 B_i があります。おいしさが最大の食品から 1 つ選んで食べます。嫌いな食品を食べる可能性があるなら `Yes`、ないなら `No` を出力してください。

## 考え方

最大のおいしさを求め、嫌いな食品の中に、それと同じおいしさのものが 1 つでもあるかを調べます。

## 小さい例で確認

入力
```text
5 3
6 8 10 7 10
3 1 4
```

出力
```text
Yes
```

3 番目はおいしさ 10 で最大です。

## コード

```python
N, K = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
m = max(A)
print("Yes" if any(A[b - 1] == m for b in B) else "No")
```

計算量：O(N)

## 間違えやすいところ

- 最大のものが何個もあることがあります。

## 覚えておきたいこと

番号の列は、**1 を引いて**リストを引く。
