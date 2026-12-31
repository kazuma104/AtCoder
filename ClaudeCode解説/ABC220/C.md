# ABC220 C - Long Sequence

[問題ページ](https://atcoder.jp/contests/abc220/tasks/abc220_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：何周するかを割り算で**

## 問題の要約

数列 A を何度も繰り返した列を、前から足していきます。合計が初めて X を超えるのは何項目ですか。

- N ≤ 10^5、X ≤ 10^18

## 考え方

1周分の合計を total とします。`X ÷ total` の商が、**まるごと進める周の数**です。

残り（余り）を超えるまで、A を前から1つずつ足します。余りは total より小さいので、必ず1周の中で終わります。

## 小さい例で確認

入力
```text
3
3 5 2
26
```

出力
```text
8
```

1周10なので2周で20（6項）。残り6は、3+5 = 8 で超えるので、6+2 = 8項目です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
X = int(input())
rounds, rest = divmod(X, sum(A))
count = rounds * N
for a in A:
    count += 1
    rest -= a
    if rest < 0:
        break
print(count)
```

計算量：O(N)

## 間違えやすいところ

- 「X 以上」ではなく「X を超える」なので、ちょうど X のときは、もう1つ進みます。

## 覚えておきたいこと

繰り返しの列は、**割り算で周の数をまとめる**。
