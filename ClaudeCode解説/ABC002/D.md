# ABC002 D - 派閥

[問題ページ](https://atcoder.jp/contests/abc002/tasks/abc002_4) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：bit全探索**

## 問題の要約

N 人の議員と、知り合いの組が M 個あります。**全員が互いに知り合い**になるように何人か選ぶとき、最大の人数を求めてください。

- N ≤ 12

## 考え方

### 選び方を全部試す

1人につき「選ぶ・選ばない」の2通りなので、全部で 2^12 = **4096通り**です。これなら全部試せます。

### bit全探索

0 から 2^N − 1 までの整数を2進数で見ると、選び方と1対1に対応します。

```
5 = 0101（2進数） → 0番目と2番目の人を選ぶ
```

`(bits >> i) & 1` が 1 なら、i 番目の人を選んでいます。

### 確認

選んだ人から2人組を全部作り、1組でも知り合いでなければ失格です。知り合いかどうかは表 `know` に入れておくと、すぐ調べられます。

## 小さい例で確認

入力
```text
4 4
1 2
1 3
2 3
3 4
```

出力
```text
3
```

議員 1, 2, 3 は互いに知り合いです。4 は 3 しか知らないので加えられません。

## コード

```python
N, M = map(int, input().split())
know = [[False] * N for _ in range(N)]
for _ in range(M):
    x, y = map(int, input().split())
    know[x - 1][y - 1] = know[y - 1][x - 1] = True

ans = 0
for bits in range(1 << N):
    members = [i for i in range(N) if (bits >> i) & 1]
    # 全部の2人組が知り合いか
    ok = all(know[a][b] for a in members for b in members if a < b)
    if ok:
        ans = max(ans, len(members))
print(ans)
```

計算量：O(2^N × N²)

## 間違えやすいところ

- 知り合い関係は両方向です。`know[x][y]` と `know[y][x]` の両方に入れます。
- M = 0 のときも1人だけの派閥は作れるので、答えは 1 です。

## 覚えておきたいこと

N が 20 くらいまでの「選ぶ・選ばない」は **bit全探索**。
