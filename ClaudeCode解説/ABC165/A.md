# ABC165 A - We Love Golf

[問題ページ](https://atcoder.jp/contests/abc165/tasks/abc165_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：範囲に倍数があるか**

## 問題の要約

A 以上 B 以下に K の倍数があるなら `OK`、ないなら `NG` を出力してください。

- B ≤ 1000

## 考え方

範囲が小さいので、全部調べます。

B 以下で最大の K の倍数 `B // K * K` が A 以上か、と考えれば 1 回で分かります。

## 小さい例で確認

入力
```text
7
500 600
```

出力
```text
OK
```

595 = 7 × 85 があります。

## コード

```python
K = int(input())
A, B = map(int, input().split())
print("OK" if B // K * K >= A else "NG")
```

計算量：O(1)

## 間違えやすいところ

- A と B の両はしも含みます。

## 覚えておきたいこと

N 以下で最大の K の倍数は `N // K * K`。
