# ABC417 A - A Substring

[問題ページ](https://atcoder.jp/contests/abc417/tasks/abc417_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両はしを取り除く**

## 問題の要約

長さ N の文字列の、先頭 A 文字と最後の B 文字を取り除いて出力してください。

## 考え方

`S[A:N - B]` です。

## 小さい例で確認

入力
```text
7 1 3
atcoder
```

出力
```text
tco
```

a と der を除きます。

## コード

```python
N, A, B = map(int, input().split())
print(input()[A:N - B])
```

計算量：O(1)

## 間違えやすいところ

- `S[A:-B]` と書くと、B = 0 のときに空になってしまいます。

## 覚えておきたいこと

後ろを除くときは、**長さから計算**すると安全。
