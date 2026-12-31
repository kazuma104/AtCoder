# ABC136 B - Uneven Numbers

[問題ページ](https://atcoder.jp/contests/abc136/tasks/abc136_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：桁数を文字列の長さで調べる**

## 問題の要約

N 以下の正の整数のうち、桁数が奇数のものの個数を求めてください。

- N ≤ 10^5

## 考え方

10 万個なので、全部調べます。桁数は `len(str(i))` で分かります。

## 小さい例で確認

入力
```text
11
```

出力
```text
9
```

1〜9 の 9 個です。

## コード

```python
N = int(input())
print(sum(len(str(i)) % 2 == 1 for i in range(1, N + 1)))
```

計算量：O(N)

## 間違えやすいところ

- 奇数の個数ではなく、桁数が奇数のものの個数です。

## 覚えておきたいこと

桁数は `len(str(i))`。
