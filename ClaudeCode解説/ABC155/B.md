# ABC155 B - Papers, Please

[問題ページ](https://atcoder.jp/contests/abc155/tasks/abc155_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：偶数だけ条件を調べる**

## 問題の要約

N 個の整数のうち、偶数のものが全部、3 か 5 で割り切れるなら `APPROVED`、そうでなければ `DENIED` を出力してください。

## 考え方

奇数は何でもよいので、「奇数、または 3 で割り切れる、または 5 で割り切れる」が、全部の数で成り立つかを調べます。

## 小さい例で確認

入力
```text
5
6 7 9 10 31
```

出力
```text
APPROVED
```

偶数の 6 は 3 で、10 は 5 で割り切れます。

## コード

```python
N = int(input())
A = map(int, input().split())
print("APPROVED" if all(a % 2 == 1 or a % 3 == 0 or a % 5 == 0 for a in A) else "DENIED")
```

計算量：O(N)

## 間違えやすいところ

- 奇数まで調べて、だめにしてしまわないようにします。

## 覚えておきたいこと

「P ならば Q」は、**「P でない、または Q」**。
