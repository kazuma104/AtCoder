# ABC420 B - Most Minority

[問題ページ](https://atcoder.jp/contests/abc420/tasks/abc420_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：投票ごとに少ない方へ点を入れる**

## 問題の要約

N 人（奇数）が M 回、0 か 1 に投票します。少ない方に投票した人が 1 点もらえます。全員が同じなら、全員が 1 点もらえます。合計点が一番高い人を、番号の小さい順に全員出力してください。

## 考え方

投票ごとに、1 の人数 y と 0 の人数 x を数えます。

- どちらかが 0 人：全員に 1 点
- x < y：0 に投票した人に 1 点
- それ以外：1 に投票した人に 1 点

## 小さい例で確認

入力
```text
3 5
11100
10101
01110
```

出力
```text
2 3
```

点は 1, 3, 3 です。3 回目は全員が 1 なので、全員に 1 点入ります。

## コード

```python
N, M = map(int, input().split())
S = [input() for _ in range(N)]
p = [0] * N
for j in range(M):
    y = sum(S[i][j] == "1" for i in range(N))
    x = N - y
    win = "0" if x < y else "1"
    for i in range(N):
        if x == 0 or y == 0 or S[i][j] == win:
            p[i] += 1
m = max(p)
print(*[i + 1 for i in range(N) if p[i] == m])
```

計算量：O(NM)

## 間違えやすいところ

- 全員同じ場合の決まりを忘れないようにします。

## 覚えておきたいこと

縦に見るときは、**外側を列**のくり返しにする。
