# ABC453 B - Sensor Data Logging

[問題ページ](https://atcoder.jp/contests/abc453/tasks/abc453_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後に保存した値を持つ**

## 問題の要約

時刻 0〜T の測定値 A_i があります。時刻 0 は必ず保存し、その後は、最後に保存した値との差が X 以上のときだけ保存します。保存した時刻と値を順に出力してください。

## 考え方

最後に保存した値を持ち、順に見て、差が X 以上なら出力して更新します。

## 小さい例で確認

入力
```text
4 3
5 6 9 7 5
```

出力
```text
0 5
2 9
4 5
```

7 は 9 との差が 2 なので保存しません。

## コード

```python
T, X = map(int, input().split())
A = list(map(int, input().split()))
last = A[0]
print(0, last)
for i in range(1, T + 1):
    if abs(A[i] - last) >= X:
        last = A[i]
        print(i, last)
```

計算量：O(T)

## 間違えやすいところ

- 1 つ前の時刻の値ではなく、最後に保存した値とくらべます。

## 覚えておきたいこと

「直前に〜したもの」は、**したときだけ更新**する。
